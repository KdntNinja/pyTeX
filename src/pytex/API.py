import uvicorn
from fastapi import APIRouter, FastAPI
from pydantic import BaseModel


class TextInput(BaseModel):
    text: str


class API:
    def __init__(self, prefix: str = "") -> None:
        self.prefix = prefix
        self.router = APIRouter()
        self.router.add_api_route("/latex", self.handle_text, methods=["POST"])

    def handle_text(self, payload: TextInput) -> dict[str, str]:
        processed = f"{self.prefix}{payload.text}"
        return {"response": processed}

    def create_app(self) -> FastAPI:
        app = FastAPI()
        app.include_router(self.router)
        return app

    def run(self, host: str = "127.0.0.1", port: int = 8000) -> None:
        uvicorn.run(self.create_app(), host=host, port=port)
