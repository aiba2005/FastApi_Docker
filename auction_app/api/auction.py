from fastapi import HTTPException, Depends, APIRouter, Query
from auction_app.db.models import Auction
from auction_app.db.schema import AuctionSchema, AuctionCreateSchema
from auction_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List, Optional


async def get_db():
    db = SessionLocal()
    try:
        yield  db
    finally:
        db.close()


auction_router = APIRouter(prefix='/auction', tags=['Auction'])


@auction_router.post('/', response_model= dict)
async def auction_create(auction: AuctionSchema, db: Session = Depends(get_db)):
    if auction.start_time >= auction.end_time:
        raise HTTPException(status_code=404, detail='Маалымат туура эмес')

    auction_db = Auction(**auction.dict())
    db.add(auction_db)
    db.commit()
    db.refresh(auction_db)
    return {'message': 'Saved'}


@auction_router.get('/', response_model=List[AuctionSchema])
async def auction_list(db: Session = Depends(get_db)):
    return db.query(Auction).all()



@auction_router.put('/', response_model=AuctionSchema)
async def auction_update(auction_id: int, auction: AuctionCreateSchema,
                        db: Session = Depends(get_db)):
    auction_db = db.query(Auction).filter(Auction.id == auction_id).first()
    if not auction_db:
        raise HTTPException(status_code=404, detail='Auction not found')

    if auction.start_time >= auction.end_time:
        raise HTTPException(status_code=404, detail='Маалымат туура эмес')

    for auction_key, auction_value, in auction.dict().items():
        setattr(auction_db, auction_key, auction_value)

    db.add(auction_db)
    db.commit()
    db.refresh(auction_db)
    return auction_db




@auction_router.delete('/{auction_id}')
async def auction_delete(auction_id: int, db: Session = Depends(get_db)):
    auction_db = db.query(Auction).filter(Auction.id == auction_id).first()
    if auction_db is None:
        raise HTTPException(status_code=404, detail='Андай маалымат жок')

    db.add(auction_db)
    db.commit()
    return {'message': 'Deleted'}



