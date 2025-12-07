from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from datetime import datetime
from auction_app.db.models import *


class UserProfileSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    password: str
    email: EmailStr
    age: Optional[int]
    role:StatusChoices
    phone_number:str

    class Config:
        from_attributes = True


class UserProfileBidSchema(BaseModel):
    first_name: str
    last_name: str

    class Config:
        from_attributes = True




class UserProfileLoginSchema(BaseModel):
    username: str
    password: str


    class Config:
        from_attributes = True


class CarOutSchema(BaseModel):
    id:int
    brand:str
    model:str
    year:int
    fuel_type:FuelChoices
    transmission:TransmissionChoices
    mileage:int
    price:float
    description:str
    images:str
    seller_id:int

    class Config:
      from_attributes = True



class CarCreateSchema(BaseModel):
    brand:str
    model:str
    year:int
    fuel_type:FuelChoices
    transmission:TransmissionChoices
    mileage:int
    price:float
    description:str
    images:str
    seller_id:int



    class Config:
      from_attributes = True



class AuctionSchema(BaseModel):
    id:int
    cars_id:int
    start_price:int
    min_price:int
    start_time:datetime
    end_time:datetime
    status:AuctionStatusChoices

    class Config:
      from_attributes = True



class AuctionCreateSchema(BaseModel):
    cars_id:int
    start_price:int
    min_price:int
    start_time:datetime
    end_time:datetime

    class Config:
      from_attributes = True





class BidSchema(BaseModel):
    id:int
    auction_id:int
    buyer_id:int
    amount:int
    created_at:datetime

    class Config:
        from_attributes = True



class BidCreateSchema(BaseModel):
    auction_id:int
    buyer_id:int
    amount:int

    class Config:
        from_attributes = True




class FeedbackSchema(BaseModel):
    id:int
    seller_id:int
    buyer_id_:int
    rating:int
    comment:str


class CartItemSchema(BaseModel):
    course_id: int
    quantity: int


    class Config:
        from_attributes = True


class CartSchema(BaseModel):
    id: int
    user_id: int
    items: List[CartItemSchema] = []
    total_price: float

    class Config:
        from_attributes = True


class CartItemCreateSchema(BaseModel):
    course_id: int

    class Config:
        from_attributes = True



class FavoriteItemSchema(BaseModel):
    course_id: int
    quantity: int

    class Config:
        from_attributes = True


class FavoriteSchema(BaseModel):
    id: int
    user_id: int
    fav_item: List[FavoriteItemSchema] = []


    class Config:
        from_attributes = True


class FavoriteItemCreateSchema(BaseModel):
    course_id: int

    class Config:
        from_attributes = True