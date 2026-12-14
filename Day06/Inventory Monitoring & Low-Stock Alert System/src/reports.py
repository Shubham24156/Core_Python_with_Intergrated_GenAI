from pathlib import Path

import pandas as pd

from config import OUTPUT_DIR
from src.logger_config import setup_logger
from src.product import Product

logger = setup_logger()


def generate_reports(inventory):
    output = Path(OUTPUT_DIR)
    summary_path = output / "inventory_summary.csv"
    low_stock_path = output / "low_stock_report.csv"
    out_of_stock_path = output / "out_of_stock_report.csv"
    cat_path = output / "category_report.csv"

    # A user can open a previous report as the working CSV in Settings.
    active = inventory.file_path
    if active is not None:
        for path in (summary_path, low_stock_path, out_of_stock_path, cat_path):
            if path.resolve() == active.resolve() or (path.exists() and active.exists() and path.samefile(active)):
                raise ValueError("A report would overwrite the active inventory. Open a different CSV first.")

    output.mkdir(parents=True, exist_ok=True)
    all_data = [
        {**p.as_record(), "inventory_value": p.get_inventory_value(), "status": p.status}
        for p in inventory.get_all_products()
    ]
    df_all = pd.DataFrame(all_data, columns=[*Product.fields, "inventory_value", "status"])

    df_all.to_csv(summary_path, index=False)
    df_all[df_all['status'] == 'Low Stock'].to_csv(low_stock_path, index=False)
    df_all[df_all['status'] == 'Out of Stock'].to_csv(out_of_stock_path, index=False)

    df_cat = df_all.groupby('category', as_index=False).agg(
        total_products=('product_id', 'count'),
        total_quantity=('quantity', 'sum'),
        total_value=('inventory_value', 'sum')
    )
    df_cat.to_csv(cat_path, index=False)

    logger.info("All CSV reports generated successfully in the output directory.")
