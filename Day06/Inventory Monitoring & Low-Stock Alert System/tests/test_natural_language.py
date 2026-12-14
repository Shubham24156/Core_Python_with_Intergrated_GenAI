import pytest
import sys
import os

# Dynamic test imports
PARENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PARENT_DIR not in sys.path:
    sys.path.append(PARENT_DIR)

from src.inventory import Inventory
from src.natural_language import NLProcessor
from src.product import Product


@pytest.fixture
def assistant(tmp_path):
    sounds = []
    inv = Inventory(tmp_path / "inventory.csv", buzzer=sounds.append)
    for pid, name, qty, reorder in [
        ("P101", "Laptop", 50, 10), ("P102", "Mouse", 5, 15),
        ("P103", "Keyboard", 12, 10), ("P104", "Monitor", 0, 5),
        ("P105", "USB Cable", 20, 2),
    ]:
        inv.add_product(Product(pid, name, "Electronics", qty, reorder, 10))
    sounds.clear()
    inv.buzzer_duration = 5
    return NLProcessor(inv), sounds


def test_nl_commands(assistant):
    nlp, sounds = assistant
    inv = nlp.inventory

    resp = nlp.process_command("What is the quantity of Laptop?")
    assert "quantity" in resp.lower() and "laptop" in resp.lower()

    resp = nlp.process_command("Add 5 laptop to stock")
    assert "successfully" in resp.lower()
    assert inv.find_product_by_name('Laptop').quantity == 55
    assert "55 units" in nlp.process_command("How many laptops are available?")
    assert not sounds


@pytest.mark.parametrize("command,expected", [
    ("Tell me the quantity of Mouse.", "LOW STOCK! Mouse has only 5"),
    ("Check Monitor stock.", "OUT OF STOCK! Monitor has zero"),
    ("What is the quantity of P104?", "OUT OF STOCK"),
    ("Show me low stock.", "Mouse"),
    ("Show me the low quantity stock.", "Mouse"),
    ("Which products are running low?", "Mouse"),
    ("List products below reorder level.", "Mouse"),
    ("Show out-of-stock products.", "Monitor"),
    ("Which products are unavailable?", "Monitor"),
    ("List empty stock products.", "Monitor"),
])
def test_spoken_alerts(assistant, command, expected):
    nlp, sounds = assistant
    assert expected in nlp.process_command(command)
    assert sounds == [5]


def test_read_only_commands(assistant):
    nlp, sounds = assistant
    assert "12 units" in nlp.process_command("Could you please tell me how many KEYBOARDS are available?")
    assert "$10.00" in nlp.process_command("What is the price of Laptop?")
    assert "$200.00" in nlp.process_command("What is the inventory value of USB Cable?")
    assert "Laptop" in nlp.process_command("Show all Electronics products.")
    assert "$870.00" in nlp.process_command("Calculate total inventory value.")
    assert "Low stock: 1" in nlp.process_command("Show inventory summary.")
    assert not sounds


def test_spoken_updates_save_and_warn(assistant):
    nlp, sounds = assistant
    for command in ("Add 10 laptops to stock.", "REMOVE 5 keyboards from stock!",
                    "Set Mouse quantity to 40.", "Update Laptop stock to 25.", "Set P103 stock to 0",
                    "Please add 5 USB cables to inventory."):
        assert "Successfully" in nlp.process_command(command)
    assert sounds == [5, 5]
    saved = Inventory(nlp.inventory.file_path)
    assert [p.quantity for p in saved.get_all_products()] == [25, 40, 0, 0, 25]


def test_unclear_or_invalid_commands_never_save(assistant):
    nlp, sounds = assistant
    inv = nlp.inventory
    inv.add_product(Product("P106", "Laptop", "Other", 8, 2, 1))
    before = inv.file_path.read_bytes()
    for command in ("Set Mouse stock to 2.5", "Set Mouse quantity to 4 or 5",
                    "Add 2 USB cables to stock and remove 1", "Remove 100 keyboards from stock",
                    "Set Monitor stock to -1", "Add 5 laptops to stock", "Add 2 Laptop to stock",
                    "Set Unknown stock to 10", "Don't remove 2 keyboards from stock"):
        assert "Successfully" not in nlp.process_command(command)
    assert inv.file_path.read_bytes() == before
    assert inv.require_product("P102").quantity == 5
    assert not sounds
