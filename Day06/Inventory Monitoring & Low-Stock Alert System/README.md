# Smart Inventory Monitoring System

Manage a single local inventory from a Windows desktop dashboard or a
command-line interface (CLI). Both interfaces work with the same CSV file.
No account, database server or API key is required.

## Features

- Manage products, add or remove stock, set quantities and track inventory value.
- Search by product ID or name and filter by category or stock status.
- Get visual warnings and two- or five-second Windows buzzer alerts.
- Ask questions and change stock using rule-based English commands.
- Import CSV and Excel files and generate four CSV reports.

## Screenshots

The Windows dashboard showing the six fictional products in the
[demo inventory](data/inventory.example.csv).

![Dashboard showing two low-stock products and one out-of-stock product](assets/dashboard.png)

## Architecture and technologies

The Tkinter/ttk GUI and the CLI call the same Python inventory service.
The English command parser uses regular expressions to call that service,
not a remote AI API. Products are stored in memory by ID. Each product
calculates its value and stock status from its current fields.

The `csv` module handles CSV input and persistence. Pandas processes
tabular data and builds reports. OpenPyXL and xlrd read Excel files.
Windows alerts use `winsound`; a worker thread keeps the GUI responsive.
The non-Windows notebook fallback uses NumPy and IPython.

```text
gui.py                  Desktop dashboard and product dialogs
main.py                 Interactive CLI
START_GUI.bat           Windows launcher
config.py               Project-relative file locations
src/
  product.py            Product validation and stock rules
  inventory.py          Inventory operations, imports and saving
  natural_language.py   English command parser
  alerts.py             Audio playback
  reports.py            CSV reports
  logger_config.py      Application logging
data/
  inventory.example.csv Public demo data
  inventory.csv         Private active inventory (created locally)
output/                 Generated reports (local)
logs/                   Application logs (local)
assets/                 Documentation screenshot
tests/                  Pytest suite
requirements.txt        Application and testing dependencies
```

## First-time setup on Windows

1. Install Python 3.10 or later from python.org, including Tcl/Tk and pip.
   Enable **Add Python to PATH** during installation.
2. Open PowerShell in the project folder containing `gui.py` and run:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
   ```

3. **Optional demo:** a fresh checkout starts empty. Before starting the app,
   copy the fictional example to the private working file. This command
   skips the copy if you already have an inventory:

   ```powershell
   if (-not (Test-Path -LiteralPath .\data\inventory.csv)) {
       Copy-Item -LiteralPath .\data\inventory.example.csv -Destination .\data\inventory.csv
   }
   ```

## Run the GUI or CLI

Double-click **START_GUI.bat** or run `.\START_GUI.bat`. The launcher prefers
the local `.venv` and otherwise uses `python` on PATH. Alternatively, run
**one** of the following commands:

```powershell
# Desktop GUI
.\.venv\Scripts\python.exe .\gui.py

# Command line
.\.venv\Scripts\python.exe .\main.py
```

If you installed the requirements without a virtual environment, use
`python` instead of `.\.venv\Scripts\python.exe`. CLI option **12** exits.

## Working with inventory

- The dashboard counts the entire inventory. Search by name or ID and
  combine category and status filters to narrow the table. **Clear** removes
  filters; **Refresh** reloads the active CSV from disk.
- Select a row to change stock, edit or delete a product. Double-click
  to edit. IDs stay fixed during edits. Deletion requires confirmation.
- The default file is `data/inventory.csv`. If missing, the app starts empty
  and creates the file on the first successful change. If it is malformed,
  correct or restore it before restarting. The app will not overwrite it on startup.
- **Settings > Open another CSV** switches the active file for the session.
  **Import CSV / Excel** instead **replaces all products in the active CSV**
  after confirmation and validation. In the CLI, use option **1** to import.
  Back up the active file before replacing it. The app won't save edits to
  `data/inventory.example.csv`; use a private copy for ongoing work.
- Successful edits save automatically through a temporary file in the same
  folder. Failed imports and failed saves leave the previous inventory intact.
  Close the file in Excel before saving. Use only one running editor per CSV;
  this is not a multi-user database.

### Import format

Use a UTF-8 CSV, an `.xlsx` workbook (OpenPyXL) or a legacy `.xls` workbook
(xlrd). The first worksheet or CSV must have a header and at least one product:

```csv
product_id,name,category,quantity,reorder_level,unit_price
P101,Laptop,Electronics,24,8,700.00
P102,Mouse,Electronics,3,5,15.00
P104,Monitor,Electronics,0,4,140.00
```

Use nonblank IDs, names and categories. IDs are unique ignoring case; format
IDs with leading zeros as text in Excel. Quantities and reorder levels must be
whole numbers of zero or more. Prices must be finite, non-negative numbers
without a currency symbol. Only the six input columns are saved. Stock status
and inventory value (quantity times unit price) are calculated automatically.

### Alerts and English commands

**Out of stock** means zero units. **Low stock** means a positive quantity at
or below the reorder level. **Normal** means above the reorder level.

Choose **2 or 5 seconds** in Settings or CLI option **9**. This session setting
applies to buttons, status selections, stock changes and English commands.
Explicit low/out-of-stock views sound an alert, as do quantity checks for
affected items and changes that enter either warning state. Refreshing the
dashboard and checking normal quantities are silent.

Windows uses `winsound.Beep`. The desktop app queues sounds on a worker
thread; the CLI waits for each sound. Check Windows output and volume if you
cannot hear it. Non-Windows IPython notebooks can request audio playback,
but browser autoplay is not guaranteed.

Enter a command in the assistant and press **Enter** or **Run Command**, or
use CLI option **10**. Examples:

```text
Tell me the quantity of Mouse.
How many keyboards are available?
Check P104 stock.
Which products are running low?
Show out-of-stock products.
Add 10 laptops to stock.
Remove 5 keyboards from stock.
Set Mouse quantity to 40.
Update Laptop stock to 25.
What is the price of Laptop?
What is the inventory value of Mouse?
Show all Electronics products.
Calculate total inventory value.
Show inventory summary.
```

This is a rule-based parser, not a chatbot. Use one command at a time and
use a product ID when names are duplicated. Stock commands save immediately.

## Reports and logs

**Generate Reports** or CLI option **8** creates `output` if needed and
replaces four CSV files for the full inventory, regardless of table filters:

- `inventory_summary.csv` - products, status and calculated value
- `low_stock_report.csv` - low-stock products
- `out_of_stock_report.csv` - products with zero quantity
- `category_report.csv` - counts, quantities and total value by category

Report generation stops if a destination would overwrite the active inventory.
Application events and errors are recorded in `logs/inventory.log`. CLI
option **11** displays the most recent log text.

## Data privacy

Inventory, imports, reports and logs can reveal product names, quantities,
prices and local paths. These files are **not encrypted**. Keep them in a
private folder and back them up separately. Do not share the whole working
folder, local ZIP archives or screenshots of real inventory.

The [.gitignore](.gitignore) excludes local inventories, workbooks, logs,
exports, archives, virtual environments and environment files. Only the
fictional example CSV is intended for publication. Ignore rules do not
remove previously tracked files or erase Git history. Check `git status`
and `git diff --cached` before committing. If a credential was ever published,
revoke or rotate it; deleting the current file is not enough.

## Run the tests

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Tests use temporary inventory and report files. The desktop test needs Tk and
a display; it skips when unavailable. Automated tests substitute audio playback.
For an audible check with the supplied sample inventory, set 5 seconds, run
`Check Mouse stock`, then `Check Laptop stock`. Expect a warning and a
five-second sound only for Mouse. Switch to 2 seconds and open
**Out-of-Stock Alert** to check the shorter sound.

## License

Released under the [MIT License](LICENSE). Keep the copyright and permission
notice with copies or substantial portions of the software.
