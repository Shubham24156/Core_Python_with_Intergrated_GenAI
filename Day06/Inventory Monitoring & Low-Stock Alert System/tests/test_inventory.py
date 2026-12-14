import pytest
import pandas as pd
import sys
import os

# Dynamic test imports
PARENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PARENT_DIR not in sys.path:
    sys.path.append(PARENT_DIR)

from src.product import Product
from src.inventory import Inventory
from src import reports

def test_product_calculations():
    p = Product('T1', 'Test', 'Misc', 10, 5, 20.0)
    assert p.get_inventory_value() == 200.0
    assert not p.is_low_stock()
    assert not p.is_out_of_stock()

    p_low = Product('T2', 'Test Low', 'Misc', 3, 5, 10.0)
    assert p_low.is_low_stock()
    assert not p_low.is_out_of_stock()

    p_out = Product('T3', 'Test Out', 'Misc', 0, 5, 10.0)
    assert not p_out.is_low_stock()
    assert p_out.is_out_of_stock()

def test_inventory_operations():
    inv = Inventory()
    inv.add_product(Product("P101", "Laptop", "Electronics", 50, 10, 999.99))

    p = inv.find_product_by_name('Laptop')
    assert p is not None
    assert p.quantity == 50

    inv.add_stock('Laptop', 10)
    assert p.quantity == 60

    inv.remove_stock('Laptop', 5)
    assert p.quantity == 55

    with pytest.raises(ValueError):
        inv.remove_stock('Laptop', 100)


def test_persist_product_lifecycle_and_alert_transitions(tmp_path):
    path = tmp_path / "data" / "stock.csv"
    sounds = []
    inv = Inventory(path, buzzer=sounds.append)
    inv.buzzer_duration = 5
    inv.add_product(Product("001", "Desk", "Furniture", 7, 3, 4.50))
    with pytest.raises(ValueError, match="Duplicate"):
        inv.add_product(Product("001", "Copy", "Test", 5, 1, 1))
    inv.remove_stock("001", 4)
    assert Inventory(path).get_low_stock_products()[0].quantity == 3
    inv.update_quantity("Desk", 1)
    inv.remove_stock("Desk", 1)
    assert Inventory(path).get_out_of_stock_products()[0].product_id == "001"
    inv.add_stock("001", 2)
    inv.update_product(Product("001", "Office Desk", "Furniture", 2, 1, 45))
    assert Inventory(path).require_product("office desk").status == "Normal"
    assert inv.get_total_value() == 90
    assert sounds == [5, 5, 5]
    inv.delete_product("001")
    assert not Inventory(path).get_all_products()


@pytest.mark.parametrize("method,amount", [
    ("add_stock", 0), ("remove_stock", -2), ("remove_stock", 12),
    ("update_quantity", -1), ("update_quantity", 3.7), ("add_stock", True),
])
def test_invalid_stock_does_not_save_or_buzz(tmp_path, method, amount):
    path = tmp_path / "inventory.csv"
    inv = Inventory(path, buzzer=pytest.fail)
    inv.add_product(Product("A", "Desk", "Office", 8, 2, 5))
    before = path.read_bytes()
    with pytest.raises(ValueError):
        getattr(inv, method)("A", amount)
    assert path.read_bytes() == before
    assert inv.require_product("A").quantity == 8


@pytest.mark.parametrize("extension", ["csv", "xlsx"])
def test_import_preserves_ids_and_rejects_bad_rows(tmp_path, extension):
    active = tmp_path / "active.csv"
    source = tmp_path / f"source.{extension}"
    inv = Inventory(active, buzzer=pytest.fail)
    inv.add_product(Product("A", "Original", "Office", 5, 0, 10))
    first = ["0002", "USB Cable", "NA", 12, 4, 8.99]

    def write(rows):
        df = pd.DataFrame(rows, columns=Product.fields)
        if extension == "csv":
            df.to_csv(source, index=False)
        else:
            df.to_excel(source, index=False, engine="openpyxl")

    write([first])
    inv.import_file(source)
    saved = active.read_bytes()
    assert Inventory(active).require_product("0002").category == "NA"
    assert inv.get_total_value() == pytest.approx(107.88)
    for bad in [
        first, ["B", " ", "Cat", 3, 1, 2], ["B", "Pen", "Cat", 2.5, 0, 1],
        ["B", "Pen", "", 2, 0, 1], ["B", "Pen", "Cat", 2, -1, 1],
        ["B", "Pen", "Cat", 2, 0, "NaN"], ["B", "Pen", "Cat", 2, 0, -5],
        ["B", "Pen", "Cat", 2, 0, "inf"], ["", "Pen", "Cat", 2, 0, 5],
    ]:
        write([["Z", "Other", "Other", 3, 1, 2], first, bad])
        with pytest.raises(ValueError):
            inv.import_file(source)
        assert list(inv.products) == ["0002"]
        assert active.read_bytes() == saved


@pytest.mark.parametrize("filename,contents", [
    ("empty.csv", ""), ("empty.csv", ",".join(Product.fields)),
    ("bad.csv", "product_id,name\nA,B"), ("bad.xlsx", "not a workbook"),
    ("bad.xls", "not a workbook"), ("bad.txt", "unsupported"),
    ("bad.csv", ",".join(Product.fields) + "\nA,B,C,2,1,4,extra"),
])
def test_reject_unreadable_import(tmp_path, filename, contents):
    source = tmp_path / filename
    source.write_text(contents, encoding="utf-8")
    inv = Inventory()
    with pytest.raises(ValueError):
        inv.import_file(source)
    with pytest.raises(FileNotFoundError):
        inv.import_file(tmp_path / "missing.csv")


def test_locked_file_keeps_previous_stock(tmp_path, monkeypatch):
    path = tmp_path / "stock.csv"
    inv = Inventory(path, buzzer=pytest.fail)
    inv.add_product(Product("A", "Pen", "Office", 7, 2, 1))

    def locked(*_args):
        raise PermissionError("File in use")

    monkeypatch.setattr(os, "replace", locked)
    with pytest.raises(PermissionError):
        inv.update_quantity("A", 0)
    assert inv.require_product("A").quantity == Inventory(path).require_product("A").quantity == 7
    assert list(tmp_path.iterdir()) == [path]


def test_public_example_can_be_imported_but_not_overwritten(tmp_path, monkeypatch):
    example = tmp_path / "inventory.example.csv"
    example.write_text(",".join(Product.fields) + "\nD1,Desk,Office,9,2,50\n", encoding="utf-8")
    monkeypatch.setattr("src.inventory.EXAMPLE_INVENTORY_PATH", example)
    preview = Inventory(example)
    with pytest.raises(ValueError, match="read-only"):
        preview.add_stock("D1", 3)
    assert preview.require_product("D1").quantity == 9
    private = Inventory(tmp_path / "inventory.csv")
    private.import_file(example)
    private.add_stock("D1", 3)
    assert Inventory(private.file_path).require_product("D1").quantity == 12
    assert Inventory(example).require_product("D1").quantity == 9


def test_reports_for_empty_and_populated_inventory(tmp_path, monkeypatch):
    output = tmp_path / "reports"
    monkeypatch.setattr(reports, "OUTPUT_DIR", output)
    inv = Inventory(buzzer=lambda _: None)
    reports.generate_reports(inv)
    assert len(list(output.glob("*.csv"))) == 4
    assert all(pd.read_csv(path).empty for path in output.glob("*.csv"))
    inv.add_product(Product("A", "Desk", "Office", 10, 2, 10.25))
    inv.add_product(Product("B", "Chair", "Office", 2, 2, 15))
    inv.add_product(Product("C", "Lamp", "Lighting", 0, 2, 9))
    reports.generate_reports(inv)
    summary = pd.read_csv(output / "inventory_summary.csv")
    assert summary["status"].tolist() == ["Normal", "Low Stock", "Out of Stock"]
    assert summary["inventory_value"].sum() == 132.5
    assert pd.read_csv(output / "low_stock_report.csv")["name"].tolist() == ["Chair"]
    assert pd.read_csv(output / "out_of_stock_report.csv")["name"].tolist() == ["Lamp"]
    categories = pd.read_csv(output / "category_report.csv").set_index("category")
    assert categories.loc["Office"].to_dict() == {
        "total_products": 2, "total_quantity": 12, "total_value": 132.5
    }


def test_reports_do_not_replace_active_inventory(tmp_path, monkeypatch):
    monkeypatch.setattr(reports, "OUTPUT_DIR", tmp_path)
    path = tmp_path / "low_stock_report.csv"
    inv = Inventory(path, buzzer=pytest.fail)
    inv.add_product(Product("D1", "Demo Desk", "Office", 9, 2, 50))
    before = path.read_bytes()
    with pytest.raises(ValueError, match="active inventory"):
        reports.generate_reports(inv)
    assert path.read_bytes() == before
    assert list(tmp_path.iterdir()) == [path]
