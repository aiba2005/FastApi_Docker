from auction_app.db.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (
    String, Integer, DateTime, Enum, ForeignKey,
    DECIMAL, Text, Boolean
)
from typing import Optional, List
from datetime import datetime
from enum import Enum as PyEnum

class StatusChoices(str, PyEnum):
    seller = 'seller'
    buyer = 'buyer'


class FuelChoices(str, PyEnum):
    benzin = 'benzin'
    elec = 'elec'
    gaz = 'gaz'


class TransmissionChoices(str, PyEnum):
    auto = 'auto'
    manual = 'manual'


class AuctionStatusChoices(str, PyEnum):
    active = 'active'
    completed = 'completed'


class UserProfile(Base):
    __tablename__ = 'user_profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(32))
    last_name: Mapped[str] = mapped_column(String(32))
    username: Mapped[str] = mapped_column(String(32))
    email: Mapped[str] = mapped_column(String(32), unique=True)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    password: Mapped[str] = mapped_column(String, nullable=False)
    role: Mapped[StatusChoices] = mapped_column(Enum(StatusChoices), default=StatusChoices.buyer)
    phone_number: Mapped[str] = mapped_column(String(12), unique=True)

    sellers: Mapped[List['Car']] = relationship('Car', back_populates='seller',
                                                cascade='all, delete-orphan')
    bid_buyer: Mapped[List['Bid']] = relationship('Bid', back_populates='buyer',
                                                  cascade='all, delete-orphan')

    feedbacks_given: Mapped[List['Feedback']] = relationship('Feedback', back_populates='buyer',  foreign_keys="Feedback.buyer_id",
                                                             cascade='all, delete-orphan')
    feedbacks_received: Mapped[List['Feedback']] = relationship('Feedback', back_populates='seller',  foreign_keys="Feedback.seller_id",
                                                                cascade='all, delete-orphan')
    cart_user: Mapped[List['Cart']] = relationship('Cart', back_populates='user', cascade='all, delete-orphan')
    user_fav: Mapped[List['Favorite']] = relationship('Favorite', back_populates='user', cascade='all, delete-orphan')
    user_token: Mapped[List['Refresh']] = relationship('Refresh', back_populates='user',
                                                            cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.last_name}, {self.first_name}'



class Refresh(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_token')
    token: Mapped[str] = mapped_column(String, nullable=False)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    def __str__(self):
        return f'{self.user}'



class Car(Base):
    __tablename__ = 'car'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    brand: Mapped[str] = mapped_column(String(32))
    model: Mapped[str] = mapped_column(String(32))
    year: Mapped[int] = mapped_column(Integer)
    fuel_type: Mapped[FuelChoices] = mapped_column(Enum(FuelChoices), default=FuelChoices.benzin)
    transmission: Mapped[TransmissionChoices] = mapped_column(Enum(TransmissionChoices), default=TransmissionChoices.manual)
    mileage: Mapped[int] = mapped_column(Integer)
    price: Mapped[int] = mapped_column(DECIMAL(10, 2))
    description: Mapped[str] = mapped_column(String(200))
    images: Mapped[List[str]] = mapped_column(String)
    seller_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'), nullable=False)
    seller: Mapped['UserProfile'] = relationship('UserProfile', back_populates='sellers')
    car_auction: Mapped[List['Auction']] = relationship('Auction', back_populates='cars',
                                                        cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.brand}, {self.model}'


class Auction(Base):
    __tablename__ = 'auction'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cars_id: Mapped[int] = mapped_column(ForeignKey('car.id'), nullable=False)
    cars: Mapped['Car'] = relationship('Car', back_populates='car_auction')
    start_price: Mapped[int] = mapped_column(Integer, default=0)
    min_price: Mapped[int] = mapped_column(Integer)
    start_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    end_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status: Mapped[AuctionStatusChoices] = mapped_column(Enum(AuctionStatusChoices), default=AuctionStatusChoices.active)
    bid_auction: Mapped[List['Bid']] = relationship('Bid', back_populates='auction',
                                                    cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.cars}'


class Bid(Base):
    __tablename__ = 'bid'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    auction_id: Mapped[int] = mapped_column(ForeignKey('auction.id'), nullable=False)
    auction: Mapped['Auction'] = relationship('Auction', back_populates='bid_auction')
    buyer_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'), nullable=False)
    buyer: Mapped['UserProfile'] = relationship('UserProfile', back_populates='bid_buyer')
    amount: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    def __str__(self):
        return f'{self.auction}, {self.buyer}'


class Feedback(Base):
    __tablename__ = 'feedback'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    seller_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'), nullable=False)
    seller: Mapped['UserProfile'] = relationship('UserProfile', back_populates='feedbacks_received',  foreign_keys=[seller_id])

    buyer_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'), nullable=False)
    buyer: Mapped['UserProfile'] = relationship('UserProfile', back_populates='feedbacks_given',  foreign_keys=[buyer_id])

    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)

    def __str__(self):
        return f'{self.seller}, {self.buyer}'



class Cart(Base):
    __tablename__ = 'cart'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'), unique=True)
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='cart_user')
    items: Mapped[List['CartItem']] = relationship('CartItem', back_populates='cart', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.user}'






class CartItem(Base):
    __tablename__ = 'cartitem'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    cart_id: Mapped[int] = mapped_column(ForeignKey('cart.id'))
    cart: Mapped[Cart] = relationship(Cart, back_populates='items')
    course_id: Mapped[int] = mapped_column(ForeignKey('car.id'))
    car: Mapped[Car] = relationship(Car)
    quantity: Mapped[int] = mapped_column(Integer, default=1)

    def __str__(self):
        return f'{self.cart}, {self.car}'




class Favorite(Base):
    __tablename__ = 'favorite'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'), unique=True)
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_fav')
    fav_item: Mapped[List['FavoriteItem']] = relationship('FavoriteItem', back_populates='favorite', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.user}'



class FavoriteItem(Base):
    __tablename__ = 'favoriteitem'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    favorite_id: Mapped[int] = mapped_column(ForeignKey('favorite.id'))
    favorite: Mapped[Favorite] = relationship(Favorite, back_populates='fav_item')
    course_id: Mapped[int] = mapped_column(ForeignKey('car.id'))
    car: Mapped[Car] = relationship(Car)
    quantity: Mapped[int] = mapped_column(Integer, default=1)

    def __str__(self):
        return f'{self.favorite}, {self.car}'