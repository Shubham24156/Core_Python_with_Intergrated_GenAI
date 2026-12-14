import math
import re


def whole_number(value, field="Quantity"):
    text = str(value).strip()
    if not re.fullmatch(r"[0-9]+", text):
        raise ValueError(f"{field} must be a non-negative whole number.")
    return int(text)


class Product:
    fields = ("product_id", "name", "category", "quantity", "reorder_level", "unit_price")

    def __init__(self, product_id, name, category, quantity, reorder_level, unit_price):
        for label, value in (("Product ID", product_id), ("Name", name), ("Category", category)):
            if not isinstance(value, (str, int)) or not str(value).strip() or "\0" in str(value):
                raise ValueError(f"{label} is required and must be valid text.")
        self.product_id = str(product_id).strip()
        self.name = str(name).strip()
        self.category = str(category).strip()
        self.quantity = whole_number(quantity)
        self.reorder_level = whole_number(reorder_level, "Reorder level")
        try:
            self.unit_price = float(str(unit_price).strip())
            valid = math.isfinite(self.quantity * self.unit_price) and math.isfinite(self.unit_price)
        except (ValueError, OverflowError) as error:
            raise ValueError("Invalid unit price or quantity.") from error
        if not valid or self.unit_price < 0:
            raise ValueError("Unit price and inventory value must be finite and non-negative.")

    @property
    def status(self):
        if self.is_out_of_stock():
            return "Out of Stock"
        return "Low Stock" if self.is_low_stock() else "Normal"

    def as_record(self):
        return {field: getattr(self, field) for field in self.fields}
            
    def get_inventory_value(self):
        return self.quantity * self.unit_price
        
    def is_low_stock(self):
        return self.quantity <= self.reorder_level and self.quantity > 0
        
    def is_out_of_stock(self):
        return self.quantity == 0
        
    def __repr__(self):
        return f"Product({self.product_id}, {self.name}, Qty: {self.quantity}, Price: ${self.unit_price:.2f})"
