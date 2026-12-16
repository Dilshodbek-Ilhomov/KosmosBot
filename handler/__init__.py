from aiogram import Router
from . import start


def setup_message_routers():
    router = Router()
    router.include_router(start.router)
    return router
