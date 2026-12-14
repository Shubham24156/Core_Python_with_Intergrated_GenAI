import os

from config import DEFAULT_INVENTORY_PATH, LOG_FILE_PATH, OUTPUT_DIR
from src.inventory import Inventory
from src.logger_config import setup_logger
from src.natural_language import NLProcessor
from src.product import Product
from src.reports import generate_reports

logger = setup_logger()


def read_product(current=None):
    fields = {}
    for field in Product.fields:
        if current and field == "product_id":
            fields[field] = current.product_id
            continue
        label = field.replace("_", " ").title()
        if current:
            old = getattr(current, field)
            fields[field] = input(f"{label} [{old}]: ").strip() or old
        else:
            fields[field] = input(f"{label}: ").strip()
    return Product(**fields)


def run_app():
    print("===============================================")
    print("Welcome to Smart Inventory Monitoring CLI App!")
    print("===============================================")

    try:
        inv = Inventory(DEFAULT_INVENTORY_PATH)
    except (OSError, ValueError) as error:
        print(f"Cannot open {DEFAULT_INVENTORY_PATH}: {error}\nCorrect the file before continuing.")
        return
    print(f"Active inventory: {inv.file_path} ({len(inv.products)} products)")

    nlp = NLProcessor(inv)

    while True:
        print("\n--- MENU ---")
        print("1. Load / Import Custom CSV/Excel File")
        print("2. Display All Products")
        print("3. Check Product Quantity")
        print("4. Show Low-Stock Products & Trigger Audio Alert")
        print("5. Show Out-of-Stock Products & Trigger Audio Alert")
        print("6. Calculate Total Inventory Value")
        print("7. Show Category-Wise Inventory")
        print("8. Generate Report Files (CSV)")
        print("9. Configure Buzzer Duration")
        print("10. Natural English Command Interface")
        print("11. View Application Logs")
        print("12. Exit")
        print("13. Add Product")
        print("14. Update Product")
        print("15. Delete Product")
        print("16. Add Stock")
        print("17. Remove Stock")
        print("18. Set Quantity")

        choice = input("Enter option (1-18): ").strip()

        try:
            if choice == '1':
                file_path = input("Enter the local path to your CSV or Excel file: ").strip().strip('"')
                if input("Replace all saved products? Type yes to confirm: ").strip().lower() == "yes":
                    inv.import_file(file_path)
                    print(f"Imported and saved {len(inv.products)} products.")
            elif choice == '2':
                prods = inv.get_all_products()
                for p in prods:
                    print(p, p.category, f"Reorder: {p.reorder_level}, Value: ${p.get_inventory_value():,.2f}, {p.status}")
            elif choice == '3':
                name = input("Enter product name or ID: ")
                print(inv.quantity_message(inv.require_product(name)))
            elif choice == '4':
                low = inv.alert_products("Low Stock")
                if low:
                    print("Low stock products:")
                    for p in low:
                        print(f" - {p.name}: {p.quantity} units (Reorder point: {p.reorder_level})")
                else:
                    print("No low-stock products found!")
            elif choice == '5':
                out = inv.alert_products("Out of Stock")
                if out:
                    print("Out of stock products:")
                    for p in out:
                        print(f" - {p.name}")
                else:
                    print("No out-of-stock products found.")
            elif choice == '6':
                print(f"Total Inventory Value: ${inv.get_total_value():,.2f}")
            elif choice == '7':
                cat = input("Enter Category (e.g., Electronics): ")
                prods = inv.get_products_by_category(cat)
                for p in prods:
                    print(p)
            elif choice == '8':
                generate_reports(inv)
                print(f"CSV reports generated in {OUTPUT_DIR}.")
            elif choice == '9':
                dur = input("Enter buzzer duration (2 or 5 seconds): ").strip()
                if dur in ['2', '5']:
                    inv.buzzer_duration = int(dur)
                    print(f"Buzzer duration configured to {inv.buzzer_duration} seconds.")
                else:
                    print("Invalid input. Keeping current configuration.")
            elif choice == '10':
                cmd = input("Ask a question / Perform command: ")
                response = nlp.process_command(cmd)
                print("Response:", response)
            elif choice == '11':
                if os.path.exists(LOG_FILE_PATH):
                    with open(LOG_FILE_PATH, encoding="utf-8", errors="replace") as f:
                        print(f.read()[-2000:])
                else:
                    print("No logs registered yet.")
            elif choice == '12':
                print("Goodbye!")
                break
            elif choice == '13':
                inv.add_product(read_product())
                print("Product added.")
            elif choice in ('14', '15', '16', '17', '18'):
                p = inv.require_product(input("Product ID or name: "))
                if choice == '14':
                    inv.update_product(read_product(p))
                    print("Product updated.")
                elif choice == '15':
                    if input(f"Delete {p.name} ({p.product_id})? Type yes: ").strip().lower() == "yes":
                        inv.delete_product(p.product_id)
                        print("Product deleted.")
                else:
                    operation = {'16': inv.add_stock, '17': inv.remove_stock, '18': inv.update_quantity}
                    operation[choice](p.product_id, input("Quantity: "))
                    print(f"{p.name}: {p.quantity} units ({p.status}).")
            else:
                print("Invalid Selection. Try again.")
        except (ValueError, KeyError, OSError) as error:
            logger.warning("Menu action failed: %s", error)
            print(f"Unable to complete action: {error}")

if __name__ == '__main__':
    run_app()
