from .wews import UserProfileAdmin, CarAdmin, RefreshAdmin
from fastapi import FastAPI
from sqladmin import Admin
from auction_app.db.database import engine


def setup_admin(store_app: FastAPI):
    admin = Admin(store_app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(CarAdmin)
    admin.add_view(RefreshAdmin)