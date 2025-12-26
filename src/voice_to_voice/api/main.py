from fastapi import APIRouter

from voice_to_voice.api.routes import (
    chat,
    utils,
)

api_router = APIRouter()

routes = [
    {"router": utils.router, "prefix": "/utils", "tags": ["utils"]},
    {"router": chat.router, "prefix": "/chat", "tags": ["chat"]},
]

for route in routes:
    api_router.include_router(**route)
