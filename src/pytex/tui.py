from textual.app import App, ComposeResult
from textual.widgets import Input, Static

from .parser import Parser


class TUI(App):
    CSS = """
    #display-box {
        dock: bottom;
        height: 8;
        border: solid green;
        padding: 1 2;
        background: $surface;
    }
    #type-input {
        margin: 1 2;
    }
    """

    def compose(self) -> ComposeResult:
        yield Input(id="type-input", placeholder="Enter your laTeX expression.")
        yield Static("The output will be displayed here.", id="display-box")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        display = str(Parser(self.query_one("#display-box")))
        display.update(event.value)
        event.input.value = ""
