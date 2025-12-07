from fastapi import HTTPException, Depends, APIRouter, Query
from auction_app.db.models import Bid, Auction
from auction_app.db.schema import BidSchema, BidCreateSchema, UserProfileBidSchema
from auction_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List, Optional


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


bid_router = APIRouter(prefix='/bid', tags=['Bid'])


@bid_router.post('/', response_model=dict)
async def bid_create(bid: BidCreateSchema, db: Session = Depends(get_db)):
    if bid.amount < 0 :
        raise HTTPException(status_code=404, detail='Маалымат туура эмес')

    bid_db = Bid(**bid.dict())
    db.add(bid_db)
    db.commit()
    db.refresh(bid_db)
    return {'message': 'Saved'}


@bid_router.get('/', response_model=List[BidSchema])
async def bid_list(db: Session = Depends(get_db)):
    return db.query(Bid).all()


@bid_router.put('/', response_model=BidSchema)
async def bid_update(bid_id: int, bid: BidCreateSchema,
                         db: Session = Depends(get_db)):
    bid_db = db.query(Bid).filter(Bid.id == bid_id).first()
    if not bid_db:
        raise HTTPException(status_code=404, detail='Bid not found')

    if bid.amount > 0:
        raise HTTPException(status_code=404, detail='Маалымат туура эмес')

    for bid_key, bid_value, in bid.dict().items():
        setattr(bid_db, bid_key, bid_value)

    db.add(bid_db)
    db.commit()
    db.refresh(bid_db)
    return bid_db


@bid_router.delete('/{auction_id}')
async def bid_delete(bid_id: int, db: Session = Depends(get_db)):
    bid_db = db.query(Bid).filter(Bid.id == bid_id).first()
    if bid_db is None:
        raise HTTPException(status_code=404, detail='Андай маалымат жок')

    db.add(bid_db)
    db.commit()
    return {'message': 'Deleted'}


@bid_router.post('/buy/{auction_id}', response_model=UserProfileBidSchema)
async def buy_car(auction_id: int, user_id: int, db: Session = Depends(get_db)):
    auction = db.query(Auction).filter(Auction.id == auction_id).first()
    if not auction:
        raise HTTPException(status_code=404, detail="Аукцион не найден")

    car_price = auction.cars.price

    new_bid = Bid(
        auction_id=auction.id,
        buyer_id=user_id,
        amount=car_price
    )

    db.add(new_bid)
    db.commit()
    db.refresh(new_bid)

    return {"message": "Ставка успешно создана"}
