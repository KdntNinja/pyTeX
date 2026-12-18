import threading

from .API import API
from .tui import TUI


def run() -> None:
    api = API()
    server_thread = threading.Thread(
        target=api.run,
        kwargs={"host": "127.0.0.1", "port": 8000},
        daemon=True,
    )
    server_thread.start()

    TUI().run()