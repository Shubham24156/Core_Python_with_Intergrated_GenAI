import re

from src.inventory import Inventory
from src.logger_config import setup_logger
from src.product import Product

logger = setup_logger()


class NLProcessor:
    def __init__(self, inventory: Inventory):
        self.inventory = inventory

    def _product(self, name: str) -> Product:
        by_id = self.inventory.find_product_by_id(name)
        by_name = self.inventory.find_product_by_name(name)
        if by_id and by_name and by_id is not by_name:
            raise ValueError(f"'{name}' matches both an ID and another product name.")
        if by_id or by_name:
            return by_id or by_name

        # Only try inflections after an exact match fails, never a partial name.
        singulars = set()
        if name.endswith("s"):
            singulars.add(name[:-1])
        if name.endswith("es"):
            singulars.add(name[:-2])
        if name.endswith("ies"):
            singulars.add(name[:-3] + "y")
        if name.endswith("mice"):
            singulars.add(name[:-4] + "mouse")
        candidates = [p for p in self.inventory.get_all_products() if p.name.casefold() in singulars]
        if len(candidates) == 1:
            return candidates[0]
        if candidates:
            raise ValueError(f"Multiple matches for '{name}'. Use a product ID.")
        raise ValueError(f"Product '{name}' not found.")

    def process_command(self, text: str) -> str:
        command = " ".join(text.casefold().split()).rstrip("?.!").strip()
        command = re.sub(r"^(?:(?:can|could|would) you )?(?:please,? )?", "", command)
        command = re.sub(r",? please$", "", command)
        try:
            return self._execute(command)
        except (ValueError, KeyError, OSError) as error:
            logger.warning("Command rejected: %s", error)
            return f"Error: {error}"

    def _execute(self, command: str) -> str:
        inv = self.inventory
        match = re.fullmatch(r"(?:update|set) (.+?) (?:quantity|stock) to ([0-9]+)", command)
        if match:
            product = self._product(match[1])
            inv.update_quantity(product.product_id, match[2])
            return f"Successfully updated {product.name} quantity to {product.quantity}."

        match = re.fullmatch(r"add ([0-9]+) (.+?)(?: to (?:stock|inventory))?", command)
        if match:
            product = self._product(match[2])
            inv.add_stock(product.product_id, match[1])
            return f"Successfully added {match[1]} to {product.name} stock. Quantity: {product.quantity}."

        match = re.fullmatch(r"remove ([0-9]+) (.+?)(?: from (?:stock|inventory))?", command)
        if match:
            product = self._product(match[2])
            inv.remove_stock(product.product_id, match[1])
            return f"Successfully removed {match[1]} from {product.name} stock. Quantity: {product.quantity}."

        query = command.replace("-", " ")
        if re.search(r"\b(low (?:quantity(?: stock)?|stock)|running low|reorder(?: level)?)\b", query):
            low = inv.alert_products("Low Stock")
            if not low:
                return "No low-stock products detected."
            return "Low stock items: " + ", ".join(f"{p.name} (Qty: {p.quantity})" for p in low)
        if re.search(r"\b(out of stock|unavailable|empty stock)\b", query):
            out = inv.alert_products("Out of Stock")
            if not out:
                return "No out-of-stock products detected."
            return "Out of stock items: " + ", ".join(p.name for p in out)

        match = re.search(r"\b(?:quantity of|stock of|how many) (.+?)(?: (?:are )?(?:available|in stock))?$", command)
        if not match:
            match = re.fullmatch(r"check (.+?) (?:stock|quantity)", command)
        if match:
            return inv.quantity_message(self._product(match[1]))

        match = re.search(r"\b(price|inventory value) of (.+)$", command)
        if match:
            product = self._product(match[2])
            if match[1] == "price":
                return f"The price of '{product.name}' is ${product.unit_price:.2f}."
            return f"The inventory value of '{product.name}' is ${product.get_inventory_value():,.2f}."

        match = re.fullmatch(r"(?:show|list)(?: me)?(?: all)? (.+?) products", command)
        if match:
            category = match[1]
            products = inv.get_products_by_category(category)
            if not products:
                return f"No products found under category '{category}'."
            return f"{products[0].category} products: " + ", ".join(
                f"{p.name} (${p.unit_price:.2f})" for p in products
            )

        if "total inventory value" in command or "total value" in command:
            return f"The total inventory value is ${inv.get_total_value():,.2f}."
        if "inventory summary" in command:
            return (f"Products: {len(inv.products)} | Low stock: {len(inv.get_low_stock_products())} | "
                    f"Out of stock: {len(inv.get_out_of_stock_products())} | "
                    f"Total value: ${inv.get_total_value():,.2f}")
        return ("Command not recognized. Try 'Check Mouse stock', 'Show low stock', "
                "'Add 10 laptops to stock' or 'Set Mouse quantity to 40'.")
