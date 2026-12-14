import logging
import sys
import threading
from types import SimpleNamespace

import pytest

import main
from src import alerts
from src.inventory import Inventory
from src.product import Product


def test_windows_beep_duration_and_failure(monkeypatch, caplog):
    calls = []

    def beep(frequency, milliseconds):
        calls.append((frequency, milliseconds))
        if milliseconds == 5000:
            raise RuntimeError("No sound device")

    monkeypatch.setitem(sys.modules, "winsound", SimpleNamespace(Beep=beep))
    monkeypatch.setattr(alerts, "sys", SimpleNamespace(platform="win32"))
    with caplog.at_level(logging.INFO, logger="SmartInventory"):
        assert alerts.trigger_buzzer(2)
        assert "Windows buzzer completed" in caplog.text
        caplog.clear()
        assert not alerts.trigger_buzzer(5)
        assert "No sound device" in caplog.text
        assert "completed" not in caplog.text
    assert calls == [(1000, 2000), (1000, 5000)]


def test_cli_uses_shared_duration_and_confirms_deletion(tmp_path, monkeypatch, capsys):
    path = tmp_path / "store.csv"
    calls = []
    monkeypatch.setattr(main, "DEFAULT_INVENTORY_PATH", path)
    monkeypatch.setattr(main, "Inventory", lambda path: Inventory(path, buzzer=calls.append))
    answers = iter([
        "13", "01", "Keyboard", "Office", "12", "10", "45",
        "9", "5", "17", "01", "2", "3", "Keyboard", "10", "Check keyboard stock.",
        "15", "01", "no", "12",
    ])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    main.run_app()
    assert calls == [5, 5, 5]
    assert capsys.readouterr().out.count("WARNING: LOW STOCK") == 2
    assert Inventory(path).require_product("01").quantity == 10


def test_desktop_workflow(tmp_path, monkeypatch):
    tk = pytest.importorskip("tkinter")
    import gui

    try:
        root = tk.Tk()
    except tk.TclError as error:
        pytest.skip(f"Tk display not available: {error}")
    root.withdraw()
    path = tmp_path / "store.csv"
    sounds = []
    threads = []

    def play(duration):
        sounds.append(duration)
        threads.append(threading.current_thread())
        return True

    monkeypatch.setattr(gui, "trigger_buzzer", play)
    app = gui.InventoryApp(root, path)
    try:
        app.inventory.add_product(Product("P1", "Desk Chair", "Office", 10, 4, 15))
        app.inventory.add_product(Product("P2", "USB Cable", "Electronics", 20, 3, 10))
        app.search.set("chair")
        assert app.table.get_children() == ("P1",)
        app.category.set("Electronics")
        app.search.set("p")
        assert app.table.get_children() == ("P2",)
        app.clear()
        app.duration.set(5)
        app.set_duration()
        app.table.selection_set("P1")
        monkeypatch.setattr(gui.simpledialog, "askstring", lambda *a, **kw: "6")
        app.stock("Remove Stock")
        app.show_status("Low Stock", True)
        assert app.table.get_children() == ("P1",)
        assert str(app.metrics[1]["text"]) == "1"
        app.command.insert(0, "Check Desk Chair stock")
        app.run_command()
        assert "LOW STOCK" in app.response.get("1.0", "end")
        app.command.insert(0, "Set Desk Chair stock to 0")
        app.run_command()
        app.show_status("Out of Stock", True)
        assert app.table.get_children() == ("P1",)
        assert str(app.metrics[2]["text"]) == "1"
        assert app.metrics[3]["text"] == "$200.00"
        assert Inventory(path).require_product("P1").quantity == 0
        app.table.selection_set("P1")
        monkeypatch.setattr(gui.messagebox, "askyesno", lambda *a, **kw: False)
        app.delete()
        assert len(app.inventory.products) == 2
        monkeypatch.setattr(gui.messagebox, "askyesno", lambda *a, **kw: True)
        app.delete()
        assert list(Inventory(path).products) == ["P2"]
        app.audio.shutdown(wait=True)
        assert sounds == [5] * 5
        assert all(thread is not threading.main_thread() for thread in threads)
    finally:
        app.close()
