import csv
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.etree.ElementTree import ParseError
from zipfile import BadZipFile

import pandas as pd
from openpyxl.utils.exceptions import InvalidFileException
from xlrd.biffh import XLRDError

from config import EXAMPLE_INVENTORY_PATH
from src.alerts import trigger_buzzer
from src.logger_config import setup_logger
from src.product import Product, whole_number

logger = setup_logger()

class Inventory:
    def __init__(self, file_path=None, buzzer=trigger_buzzer):
        self.products: dict[str, Product] = {}
        self.file_path = Path(file_path) if file_path is not None else None
        self.buzzer = buzzer
        self.buzzer_duration = 2
        if self.file_path is not None:
            if self.file_path.suffix.lower() != ".csv":
                raise ValueError("The active inventory must be a CSV file.")
            if self.file_path.exists():
                self.products = self._read(self.file_path, allow_empty=True)
            else:
                logger.info("Starting a new inventory at %s", self.file_path)

    def load_from_csv(self, file_path):
        self.import_file(file_path)

    def load_from_excel(self, file_path):
        self.import_file(file_path)

    def import_file(self, file_path):
        self._commit(self._read(Path(file_path)))

    def _read(self, path, allow_empty=False):
        try:
            suffix = path.suffix.lower()
            if suffix == ".csv":
                with path.open(encoding="utf-8-sig", newline="") as source:
                    reader = csv.reader(source, strict=True)
                    headers = next(reader, [])
                    rows = []
                    for row in reader:
                        if not row:
                            continue
                        if len(row) != len(headers):
                            raise ValueError(f"Wrong number of fields on line {reader.line_num}.")
                        rows.append(row)
                    df = pd.DataFrame(rows, columns=headers)
            elif suffix in (".xls", ".xlsx"):
                engine = "openpyxl" if suffix == ".xlsx" else "xlrd"
                df = pd.read_excel(path, engine=engine, dtype=str, keep_default_na=False, header=None)
                if not df.empty:
                    df.columns = df.iloc[0]
                    df = df.iloc[1:]
            else:
                raise ValueError("Choose a CSV, XLSX or XLS file.")
            if df.columns.has_duplicates:
                raise ValueError("Duplicate column names in import file.")
            missing = set(Product.fields) - set(df.columns)
            if missing:
                raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
            if df.empty and not allow_empty:
                raise ValueError("The import contains no products.")

            products = {}
            ids = set()
            for number, row in enumerate(df[list(Product.fields)].to_dict("records"), 2):
                try:
                    product = Product(**row)
                except ValueError as error:
                    raise ValueError(f"Row {number}: {error}") from error
                key = product.product_id.casefold()
                if key in ids:
                    raise ValueError(f"Row {number}: Duplicate product ID {product.product_id}.")
                ids.add(key)
                products[product.product_id] = product
        except (OSError, ValueError) as error:
            logger.error("Cannot load inventory from %s: %s", path, error)
            raise
        except (csv.Error, BadZipFile, InvalidFileException, XLRDError, ParseError,
                KeyError, IndexError, TypeError, RuntimeError, EOFError, ImportError) as error:
            logger.exception("Cannot read inventory from %s", path)
            raise ValueError(f"Cannot read {path.name}: {error}") from error
        logger.info("Inventory loaded from %s (%d products)", path, len(products))
        return products

    def save_to_csv(self, file_path):
        self._write(Path(file_path), self.products)

    def _write(self, path, products):
        if path.resolve() == Path(EXAMPLE_INVENTORY_PATH).resolve():
            raise ValueError("The public example is read-only. Import it into a private inventory instead.")
        temporary = None
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with NamedTemporaryFile("w", dir=path.parent, suffix=".tmp", delete=False,
                                    encoding="utf-8", newline="") as target:
                temporary = Path(target.name)
                writer = csv.DictWriter(target, fieldnames=Product.fields)
                writer.writeheader()
                writer.writerows(p.as_record() for p in products.values())
            os.replace(temporary, path)
        except (OSError, ValueError, csv.Error):
            logger.exception("Failed to save inventory to %s", path)
            if temporary is not None:
                temporary.unlink(missing_ok=True)
            raise
        logger.info("Inventory saved to %s", path)

    def _commit(self, products):
        if self.file_path is not None:
            self._write(self.file_path, products)
        self.products = products

    def add_product(self, product):
        if self.find_product_by_id(product.product_id):
            raise ValueError(f"Duplicate product ID: {product.product_id}")
        self._commit({**self.products, product.product_id: product})
        logger.info("Product added: %s", product)
        self._alert_change(product, None)

    def update_product(self, product):
        previous = self.products.get(product.product_id)
        if previous is None:
            raise KeyError(f"Unknown product ID: {product.product_id}")
        self._commit({**self.products, product.product_id: product})
        logger.info("Product updated: %s", product)
        self._alert_change(product, previous.status)

    def delete_product(self, product_id):
        products = self.products.copy()
        removed = products.pop(product_id)
        self._commit(products)
        logger.info("Product deleted: %s", removed)

    def get_all_products(self):
        return list(self.products.values())

    def find_product_by_id(self, product_id):
        key = str(product_id).strip()
        if key in self.products:
            return self.products[key]
        return next((p for k, p in self.products.items() if k.casefold() == key.casefold()), None)

    def find_product_by_name(self, name):
        target = str(name).strip().casefold()
        matches = [p for p in self.products.values() if p.name.casefold() == target]
        if len(matches) > 1:
            raise ValueError(f"Multiple products named '{name}'. Use the product ID.")
        return matches[0] if matches else None

    def require_product(self, name_or_id):
        product = self.find_product_by_id(name_or_id) or self.find_product_by_name(name_or_id)
        if product is None:
            raise KeyError(f"Product '{name_or_id}' not found.")
        return product

    def _set_stock(self, product, quantity):
        previous = product.status
        changed = Product(**{**product.as_record(), "quantity": quantity})
        if self.file_path is not None:
            self._write(self.file_path, {**self.products, product.product_id: changed})
        # Existing callers keep references to products across stock operations.
        product.quantity = changed.quantity
        self._alert_change(product, previous)

    def update_quantity(self, name_or_id, quantity):
        p = self.require_product(name_or_id)
        self._set_stock(p, quantity)
        logger.info(f"Updated {p.name} quantity to {p.quantity}")

    def add_stock(self, name_or_id, quantity):
        p = self.require_product(name_or_id)
        quantity = whole_number(quantity)
        if quantity <= 0:
            raise ValueError("Quantity to add must be positive.")
        self._set_stock(p, p.quantity + quantity)
        logger.info(f"Added {quantity} items to {p.name}. New quantity: {p.quantity}")

    def remove_stock(self, name_or_id, quantity):
        p = self.require_product(name_or_id)
        quantity = whole_number(quantity)
        if quantity <= 0:
            raise ValueError("Quantity to remove must be positive.")
        if p.quantity < quantity:
            raise ValueError(f"Insufficient stock for {p.name}. Available: {p.quantity}, requested removal: {quantity}")
        self._set_stock(p, p.quantity - quantity)
        logger.info(f"Removed {quantity} items from {p.name}. New quantity: {p.quantity}")

    def _alert(self, status):
        logger.warning("%s alert triggered (%s seconds)", status, self.buzzer_duration)
        self.buzzer(self.buzzer_duration)

    def _alert_change(self, product, previous):
        if product.status != previous and product.status != "Normal":
            self._alert(product.status)

    def alert_products(self, status):
        if status not in ("Low Stock", "Out of Stock"):
            raise ValueError("Choose Low Stock or Out of Stock.")
        self._alert(status)
        return [p for p in self.products.values() if p.status == status]

    def quantity_message(self, product):
        if product.is_low_stock():
            self._alert(product.status)
            return f"WARNING: LOW STOCK! {product.name} has only {product.quantity} units remaining."
        if product.is_out_of_stock():
            self._alert(product.status)
            return f"WARNING: OUT OF STOCK! {product.name} has zero units available."
        return f"Available quantity for {product.name}: {product.quantity} units. Stock level is normal."

    def get_low_stock_products(self):
        return [p for p in self.products.values() if p.is_low_stock()]

    def get_out_of_stock_products(self):
        return [p for p in self.products.values() if p.is_out_of_stock()]

    def get_total_value(self):
        return sum(p.get_inventory_value() for p in self.products.values())

    def get_products_by_category(self, category):
        target = category.strip().lower()
        return [p for p in self.products.values() if p.category.lower() == target]
