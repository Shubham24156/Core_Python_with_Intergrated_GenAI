import tkinter as tk
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog, ttk
from tkinter.scrolledtext import ScrolledText

from config import DEFAULT_INVENTORY_PATH, OUTPUT_DIR
from src.alerts import trigger_buzzer
from src.inventory import Inventory
from src.logger_config import setup_logger
from src.natural_language import NLProcessor
from src.product import Product
from src.reports import generate_reports

logger = setup_logger()
NAVY = "#142942"
TEAL = "#006b6a"
SLATE = "#526479"
SURFACE = "#f0f4f8"
LOW = "#924b08"
OUT = "#ac2737"
LABELS = ("Product ID", "Product name", "Category", "Quantity", "Reorder level", "Unit price")


class ProductDialog(simpledialog.Dialog):
    def __init__(self, parent, inventory, product=None):
        self.inventory = inventory
        self.product = product
        self.entries = {}
        super().__init__(parent, "Update Product" if product else "Add Product")

    def body(self, master):
        for row, (field, label) in enumerate(zip(Product.fields, LABELS)):
            ttk.Label(master, text=label).grid(row=row, column=0, sticky="w", padx=10, pady=6)
            entry = ttk.Entry(master, width=32)
            entry.grid(row=row, column=1, padx=10, pady=6)
            if self.product:
                entry.insert(0, str(getattr(self.product, field)))
                if field == "product_id":
                    entry.configure(state="readonly")
            self.entries[field] = entry
        return self.entries["name" if self.product else "product_id"]

    def validate(self):
        try:
            product = Product(**{field: entry.get() for field, entry in self.entries.items()})
            if self.product:
                self.inventory.update_product(product)
            else:
                self.inventory.add_product(product)
        except (OSError, ValueError, KeyError) as error:
            logger.warning("Cannot save product: %s", error)
            messagebox.showerror("Cannot save product", str(error), parent=self)
            return False
        self.result = product
        return True


class InventoryApp:
    def __init__(self, root, file_path=DEFAULT_INVENTORY_PATH):
        self.root = root
        self.inventory = Inventory(file_path, buzzer=self.play_sound)
        self.processor = NLProcessor(self.inventory)
        self.audio = ThreadPoolExecutor(max_workers=1, thread_name_prefix="buzzer")
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.title("Smart Inventory Monitoring System")
        root.geometry(f"{min(1180, root.winfo_screenwidth()-40)}x{min(760, root.winfo_screenheight()-95)}")
        root.minsize(900, 570)
        root.configure(background=SURFACE)
        root.columnconfigure(0, weight=1)
        root.rowconfigure(3, weight=1)

        self.search = tk.StringVar(root)
        self.category = tk.StringVar(root, "All categories")
        self.status = tk.StringVar(root, "All statuses")
        self.duration = tk.IntVar(root, self.inventory.buzzer_duration)
        self.metrics = []
        self._style()
        self._header()
        self._filters()
        self._table()
        self._actions()
        self._assistant()
        self.footer = ttk.Label(root, foreground=SLATE, padding=(18, 5))
        self.footer.grid(row=6, column=0, sticky="ew")
        self.search.trace_add("write", lambda *_: self.refresh())
        self.refresh()

    def _style(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure(".", font=("Segoe UI", 10), background=SURFACE, foreground=NAVY)
        style.configure("TButton", padding=(9, 6), background="white", bordercolor="#ced8e3")
        style.map("TButton", background=[("active", "#dae7f2")])
        style.configure("Accent.TButton", background=TEAL, foreground="white", bordercolor=TEAL)
        style.map("Accent.TButton", background=[("active", "#005553")])
        style.configure("Danger.TButton", foreground=OUT)
        style.configure("Treeview", rowheight=29, background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), padding=5)
        style.map("Treeview", background=[("selected", "#225777")], foreground=[("selected", "white")])
        style.configure("Card.TFrame", background="white")
        style.configure("Header.TFrame", background=NAVY)

    def _header(self):
        header = ttk.Frame(self.root, padding=(18, 12), style="Header.TFrame")
        header.grid(row=0, column=0, sticky="ew")
        ttk.Label(header, text="Smart Inventory", font=("Segoe UI", 17, "bold"),
                  foreground="white", background=NAVY).pack(side="left")
        for text, action in (("Settings", self.settings), ("Generate Reports", self.reports),
                             ("Import CSV / Excel", self.import_file)):
            ttk.Button(header, text=text, command=action).pack(side="right", padx=4)

        cards = ttk.Frame(self.root)
        cards.grid(row=1, column=0, sticky="ew", padx=14, pady=(12, 6))
        for column, (title, color) in enumerate((
            ("Total products", NAVY), ("Low stock", LOW),
            ("Out of stock", OUT), ("Total inventory value", TEAL)
        )):
            cards.columnconfigure(column, weight=1, uniform="cards")
            card = ttk.Frame(cards, style="Card.TFrame", padding=(14, 7))
            card.grid(row=0, column=column, sticky="ew", padx=4)
            ttk.Label(card, text=title, foreground=SLATE, background="white").pack(anchor="w")
            metric = ttk.Label(card, foreground=color, background="white", font=("Segoe UI", 16, "bold"))
            metric.pack(anchor="w")
            self.metrics.append(metric)

    def _filters(self):
        bar = ttk.Frame(self.root)
        bar.grid(row=2, column=0, sticky="ew", padx=18, pady=6)
        bar.columnconfigure(1, weight=1)
        ttk.Label(bar, text="Name or ID").grid(row=0, column=0, padx=(0, 8))
        ttk.Entry(bar, textvariable=self.search).grid(row=0, column=1, sticky="ew", ipady=3)
        self.categories = ttk.Combobox(bar, state="readonly", textvariable=self.category, width=19)
        self.categories.grid(row=0, column=2, padx=8)
        self.categories.bind("<<ComboboxSelected>>", lambda _: self.refresh())
        statuses = ttk.Combobox(bar, state="readonly", textvariable=self.status, width=15,
                                values=("All statuses", "Normal", "Low Stock", "Out of Stock"))
        statuses.grid(row=0, column=3)
        statuses.bind("<<ComboboxSelected>>", lambda _: self.show_status(self.status.get()))
        ttk.Button(bar, text="Clear", command=self.clear).grid(row=0, column=4, padx=8)
        ttk.Button(bar, text="Refresh", command=self.reload).grid(row=0, column=5)

    def _table(self):
        frame = ttk.Frame(self.root)
        frame.grid(row=3, column=0, sticky="nsew", padx=18, pady=4)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)
        columns = (*Product.fields, "inventory_value", "status")
        self.table = ttk.Treeview(frame, columns=columns, show="headings", selectmode="browse", height=6)
        self.table.grid(row=0, column=0, sticky="nsew")
        for index, (column, label, width) in enumerate(zip(
            columns, (*LABELS, "Inventory value", "Stock status"), (96, 170, 130, 89, 115, 105, 132, 128)
        )):
            anchor = "e" if 3 <= index <= 6 else "w"
            self.table.heading(column, text=label, anchor=anchor)
            self.table.column(column, width=width, minwidth=width, anchor=anchor)
        self.table.tag_configure("Low Stock", background="#fff3da", foreground=LOW)
        self.table.tag_configure("Out of Stock", background="#ffe8eb", foreground=OUT)
        self.table.tag_configure("Normal", foreground="#126254")
        self.table.bind("<Double-1>", lambda event: self.edit() if self.table.identify_row(event.y) else None)
        vertical = ttk.Scrollbar(frame, orient="vertical", command=self.table.yview)
        horizontal = ttk.Scrollbar(frame, orient="horizontal", command=self.table.xview)
        vertical.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")
        self.table.configure(yscrollcommand=vertical.set, xscrollcommand=horizontal.set)

    def _actions(self):
        bar = ttk.Frame(self.root)
        bar.grid(row=4, column=0, sticky="ew", padx=15, pady=5)
        buttons = (
            ("Add Product", self.add, "Accent.TButton"),
            ("Update Product", self.edit, "TButton"),
            ("Delete Product", self.delete, "Danger.TButton"),
            ("Add Stock", lambda: self.stock("Add Stock"), "TButton"),
            ("Remove Stock", lambda: self.stock("Remove Stock"), "TButton"),
            ("Set Quantity", lambda: self.stock("Set Quantity"), "TButton"),
            ("Low-Stock Alert", lambda: self.show_status("Low Stock", True), "TButton"),
            ("Out-of-Stock Alert", lambda: self.show_status("Out of Stock", True), "Danger.TButton"),
        )
        controls = [ttk.Button(bar, text=label, width=0, style=style, command=action)
                    for label, action, style in buttons]
        required = sum(control.winfo_reqwidth() + 6 for control in controls)

        def arrange(width):
            columns = 8 if width >= required else 4
            for index, control in enumerate(controls):
                bar.columnconfigure(index, weight=int(index < columns))
                control.grid(row=index // columns, column=index % columns, sticky="ew", padx=3, pady=2)

        arrange(self.root.winfo_screenwidth() - 70)
        bar.bind("<Configure>", lambda event: arrange(event.width))

    def _assistant(self):
        panel = ttk.Frame(self.root, style="Card.TFrame", padding=(12, 8))
        panel.grid(row=5, column=0, sticky="ew", padx=18, pady=(5, 0))
        panel.columnconfigure(0, weight=1)
        ttk.Label(panel, text="Inventory assistant     Try:  Check Mouse stock   |   Show low stock   |   Add 10 laptops to stock",
                  background="white", foreground=SLATE).grid(row=0, column=0, sticky="w", pady=(0, 5))
        self.command = ttk.Entry(panel)
        self.command.grid(row=1, column=0, sticky="ew", ipady=3)
        self.command.bind("<Return>", lambda _: self.run_command())
        ttk.Button(panel, text="Run Command", command=self.run_command, style="Accent.TButton").grid(
            row=1, column=1, padx=(8, 0))
        self.response = ScrolledText(panel, height=2, wrap="word", font=("Segoe UI", 10),
                                     foreground=NAVY, relief="flat", state="disabled")
        self.response.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(5, 0))
        self.say("Select a product to edit stock, or type a command above. Changes save automatically.")

    def say(self, text):
        self.response.configure(state="normal")
        self.response.delete("1.0", "end")
        self.response.insert("1.0", text)
        self.response.configure(state="disabled")

    def refresh(self):
        inv = self.inventory
        products = inv.get_all_products()
        values = (len(products), len(inv.get_low_stock_products()), len(inv.get_out_of_stock_products()),
                  f"${inv.get_total_value():,.2f}")
        for widget, value in zip(self.metrics, values):
            widget.configure(text=value)
        categories = ["All categories", *sorted({p.category for p in products}, key=str.casefold)]
        self.categories.configure(values=categories)
        if self.category.get() not in categories:
            self.category.set(categories[0])

        query = self.search.get().strip().casefold()
        status, category = self.status.get(), self.category.get()
        selection = self.table.selection()
        self.table.delete(*self.table.get_children())
        for p in products:
            if query not in p.name.casefold() and query not in p.product_id.casefold():
                continue
            if category != "All categories" and p.category != category:
                continue
            if status != "All statuses" and p.status != status:
                continue
            self.table.insert("", "end", iid=p.product_id, tags=(p.status,), values=(
                p.product_id, p.name, p.category, p.quantity, p.reorder_level, f"${p.unit_price:,.2f}",
                f"${p.get_inventory_value():,.2f}", p.status))
        if selection and self.table.exists(selection[0]):
            self.table.selection_set(selection[0])
        self.footer.configure(foreground=SLATE, text=f"Showing {len(self.table.get_children())} of {len(products)}"
                              f"    |    Buzzer: {inv.buzzer_duration}s    |    {inv.file_path}")

    def clear(self):
        self.status.set("All statuses")
        self.category.set("All categories")
        self.search.set("")

    def show_status(self, status, reset=False):
        if reset:
            self.clear()
        self.status.set(status)
        self.refresh()
        if status in ("Low Stock", "Out of Stock"):
            self.inventory.alert_products(status)
        self.say(f"{status}: {len(self.table.get_children())} matching products.")

    def selected(self):
        selection = self.table.selection()
        if selection:
            return self.inventory.products[selection[0]]
        self.say("Select a product in the table first.")
        return None

    def add(self):
        product = ProductDialog(self.root, self.inventory).result
        if product:
            self.clear()
            self.table.selection_set(product.product_id)
            self.table.see(product.product_id)
            self.say(f"Added {product.name}: {product.status}.")

    def edit(self):
        product = self.selected()
        if product:
            changed = ProductDialog(self.root, self.inventory, product).result
            if changed:
                self.refresh()
                self.say(f"Updated {changed.name}: {changed.status}.")

    def delete(self):
        product = self.selected()
        if product and messagebox.askyesno("Delete Product", f"Delete {product.name} ({product.product_id})?"
                                           "\nThis cannot be undone.", parent=self.root, default="no"):
            try:
                self.inventory.delete_product(product.product_id)
            except (OSError, ValueError, KeyError) as error:
                self.error(error)
                return
            self.refresh()
            self.say(f"Deleted {product.name}.")

    def stock(self, action):
        product = self.selected()
        if not product:
            return
        amount = simpledialog.askstring(action, f"{product.name} ({product.quantity} available)\nQuantity:",
                                        parent=self.root)
        if amount is None:
            return
        operations = {"Add Stock": self.inventory.add_stock, "Remove Stock": self.inventory.remove_stock,
                      "Set Quantity": self.inventory.update_quantity}
        try:
            operations[action](product.product_id, amount)
        except (ValueError, OSError, KeyError) as error:
            self.error(error)
            return
        self.refresh()
        self.say(f"{product.name}: {product.quantity} units. {product.status}.")

    def run_command(self):
        self.say(self.processor.process_command(self.command.get()))
        self.command.delete(0, "end")
        self.refresh()

    def error(self, error):
        logger.error("Desktop action failed: %s", error)
        messagebox.showerror("Unable to complete action", str(error), parent=self.root)

    def import_file(self):
        path = filedialog.askopenfilename(parent=self.root, title="Import inventory",
                                          filetypes=[("Inventory files", "*.csv *.xlsx *.xls")])
        if not path or not messagebox.askyesno("Replace inventory?", f"Replace all products in\n"
                                               f"{self.inventory.file_path}\nwith the contents of\n{path}?",
                                               parent=self.root, default="no"):
            return
        try:
            self.inventory.import_file(path)
        except (ValueError, OSError) as error:
            self.error(error)
            return
        self.clear()
        self.say(f"Imported and saved {len(self.inventory.products)} products.")

    def reports(self):
        try:
            generate_reports(self.inventory)
        except (OSError, ValueError) as error:
            self.error(error)
            return
        self.say(f"Four CSV reports saved to {OUTPUT_DIR}")

    def reload(self, path=None):
        path = path or self.inventory.file_path
        try:
            if path and not path.exists():
                raise FileNotFoundError(f"File not found: {path}")
            inventory = Inventory(path, buzzer=self.play_sound)
        except (OSError, ValueError) as error:
            self.error(error)
            return
        inventory.buzzer_duration = self.duration.get()
        self.inventory = inventory
        self.processor = NLProcessor(inventory)
        self.clear()
        self.say(f"Loaded {len(inventory.products)} products.")

    def settings(self):
        panel = tk.Toplevel(self.root)
        panel.title("Settings")
        panel.transient(self.root)
        frame = ttk.Frame(panel, padding=18)
        frame.pack()
        ttk.Label(frame, text="Buzzer duration", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        for seconds in (2, 5):
            ttk.Radiobutton(frame, text=f"{seconds} seconds", variable=self.duration, value=seconds,
                            command=self.set_duration).pack(anchor="w", pady=3)
        ttk.Label(frame, text="Active CSV for this session", font=("Segoe UI", 11, "bold")).pack(
            anchor="w", pady=(15, 5))
        ttk.Label(frame, text=str(self.inventory.file_path), wraplength=420).pack(anchor="w")

        def choose():
            path = filedialog.askopenfilename(parent=panel, title="Open inventory",
                                              filetypes=[("CSV inventory", "*.csv")])
            if path:
                panel.destroy()
                self.reload(Path(path))

        ttk.Button(frame, text="Open another CSV", command=choose).pack(side="left", pady=(14, 0))
        ttk.Button(frame, text="Done", command=panel.destroy).pack(side="right", pady=(14, 0))
        panel.grab_set()

    def set_duration(self):
        self.inventory.buzzer_duration = self.duration.get()
        self.refresh()

    def play_sound(self, duration):
        future = self.audio.submit(trigger_buzzer, duration)

        def check():
            if not future.done():
                self.root.after(100, check)
            elif not future.result():
                self.footer.configure(text="Buzzer playback failed. Check Windows audio settings and the application log.",
                                      foreground=OUT)

        self.root.after(100, check)

    def close(self):
        self.audio.shutdown(wait=False, cancel_futures=True)
        self.root.destroy()


def main():
    root = tk.Tk()
    try:
        InventoryApp(root)
    except (ValueError, OSError) as error:
        messagebox.showerror("Cannot open inventory", f"{error}\nCorrect the file and reopen the application.",
                             parent=root)
        root.destroy()
        return
    root.mainloop()


if __name__ == "__main__":
    main()
