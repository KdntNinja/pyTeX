import httpx
from textual import work
from textual.app import App, ComposeResult
from textual.widgets import Input, Static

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

    API_URL = "http://127.0.0.1:8000/latex"

    def compose(self) -> ComposeResult:
        yield Input(id="type-input", placeholder="Enter your laTeX expression.")
        yield Static("The output will be displayed here.", id="display-box")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        text = event.value
        event.input.value = ""
        if text:
            self.send_to_api(text)

    def loading_bar(self) -> ComposeResult:
        pass

    @work(exclusive=True)
    async def send_to_api(self, text:str):
        display = self.query_one("#display-box", Static)
        display.update("Sending...")
        try:
            async with httpx.AsyncClient(timeout=0.5) as client:
                response = await client.post(self.API_URL, json={"text": text})
                response.raise_for_status()
                data = response.json()
                display.update(data.get("responce", ""))
        except httpx.HTTPStatusError as e:
            display.update(str(e))
