from fastapi import APIRouter

from app.api.routes import cmd, users, login, ticket, order, location, event

api_router = APIRouter()
api_router.include_router(cmd.router)
api_router.include_router(users.router)
api_router.include_router(ticket.router)
api_router.include_router(order.router)
api_router.include_router(location.router)
api_router.include_router(event.router)
api_router.include_router(login.router)

