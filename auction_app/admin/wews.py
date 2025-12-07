from auction_app.db.models import UserProfile, Car, Refresh
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]


class CarAdmin(ModelView, model=Car):
    column_list = [Car.brand, Car.model]


class RefreshAdmin(ModelView, model=Refresh):
    column_list = [Refresh.id]