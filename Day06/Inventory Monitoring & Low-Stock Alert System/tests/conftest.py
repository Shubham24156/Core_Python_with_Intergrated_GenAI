import logging

import pytest


@pytest.fixture(autouse=True)
def isolate_application_log(monkeypatch):
    # Keep simulated failures out of the user's log while retaining pytest capture.
    monkeypatch.setattr(logging.getLogger("SmartInventory"), "handlers", [logging.NullHandler()])
