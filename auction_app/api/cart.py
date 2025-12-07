from fastapi import HTTPException, Depends, APIRouter
from auction_app.db.models import Cart, CartItem, Car
from auction_app.db.schema import CartSchema, CartItemSchema, CartItemCreateSchema
from auction_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

cart_router = APIRouter(prefix='/cart', tags=['Cart'])

@cart_router.get('/', response_model=CartSchema)
async def cart_list(user_id: int, db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart:
        raise HTTPException(status_code=404, detail='Cart not found')

    cart_items = db.query(CartItem).filter(CartItem.cart_id == cart.id).all()

    total_price = sum(db.query(Car.price).filter(Car.id == item.course_id).scalar() for item in cart_items)


    return {
        "id": cart.id,
        "user_id": cart.user_id,
        "items": cart.items,
        "total_price": total_price

    }


@cart_router.post('/', response_model=CartItemSchema)
async def cart_add(item_data: CartItemCreateSchema, user_id: int,
                   db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart:
        cart = Cart(user_id=user_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)

    car = db.query(Car).filter(Car.id == item_data.course_id).first()
    if not car:
        raise HTTPException(status_code=404, detail='Car not found')

    car_item = db.query(CartItem).filter(CartItem.cart_id == cart.id,
                                             CartItem.course_id == item_data.course_id).first()

    if car_item:
        raise HTTPException(status_code=404, detail='Car saved')

    cart_item = CartItem(cart_id=cart.id, product_id=item_data.product_id)
    db.add(cart_item)
    db.commit()
    db.refresh(cart_item)

    return cart_item


@cart_router.delete('/{car_id}')
async def cart_delete(car_id: int, user_id: int, db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart:
        raise HTTPException(status_code=404, detail='Корзина не найдена')

    cart_item = db.query(CartItem).filter(CartItem.cart_id == cart.id,
                                          CartItem.course_id == car_id).first()

    if not cart_item:
        raise HTTPException(status_code=404, detail='продукт отсуствует в корзине')

    db.delete(cart_item)
    db.commit()
    return {'message': 'Продукт удален из корзины'}
