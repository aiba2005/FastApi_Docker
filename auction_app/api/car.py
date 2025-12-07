from fastapi import HTTPException, Depends, APIRouter, Query
from auction_app.db.models import Car, StatusChoices, FuelChoices
from auction_app.db.schema import CarCreateSchema, CarOutSchema
from auction_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List, Optional


async def get_db():
    db = SessionLocal()
    try:
        yield  db
    finally:
        db.close()


car_router = APIRouter(prefix='/car', tags=['Car'])


@car_router.post('/', response_model= dict)
async def car_create(car: CarCreateSchema, db: Session = Depends(get_db)):
    car_db = Car(**car.dict())
    db.add(car_db)
    db.commit()
    db.refresh(car_db)
    return {'message': 'Saved'}


@car_router.get('/search/', response_model=List[CarOutSchema])
async def search_car(car_name: str, db: Session =Depends(get_db)):
    car_db = db.query(Car).filter(Car.course_name.ilike(f'%{car_name}%')).all()
    if not car_db:
        raise HTTPException(status_code=404, detail='Car not found')
    return car_db




@car_router.get('/', response_model=List[CarOutSchema])
async def car_list(min_price: Optional[float] = Query(None, alias='price[from]'),
                      max_price: Optional[float] =  Query(None, alias='price[to]'),
                      transmission_car: Optional[StatusChoices] = None,
                      fuel_car: Optional[FuelChoices] = None,
                      db: Session =Depends(get_db)):


    query = db.query(Car)

    if min_price is not  None:
        query = query.filter(Car.price >= min_price)

    if max_price is not None:
        query = query.filter(Car.price <= max_price)

    if transmission_car:
        query = query.filter(Car.transmission == transmission_car)

    if fuel_car:
        query = query.filter(Car.fuel_type == fuel_car)

    car = query.all()

    if not car:
        raise HTTPException(status_code=404, detail='Car not found')

    return car




@car_router.get('{car_id}/', response_model=List[CarOutSchema])
async def car_detail(car_id: int, db: Session =Depends(get_db)):
    car_db = db.query(Car).filter(Car.id == car_id).first()
    if not car_db:
        raise HTTPException(status_code=404, detail='Car not found')
    return [car_db]



@car_router.put('/', response_model=CarOutSchema)
async def car_update(car_id: int, car: CarCreateSchema,
                        db: Session = Depends(get_db)):
    car_db = db.query(Car).filter(Car.id == car_id).first()
    if not car_db:
        raise HTTPException(status_code=404, detail='Car not found')

    for car_key, car_value, in car.dict().items():
        setattr(car_db, car_key, car_value)

    db.add(car_db)
    db.commit()
    db.refresh(car_db)
    return car_db




@car_router.delete('/{car_id}')
async def car_delete(car_id: int, db: Session = Depends(get_db)):
    car_db = db.query(Car).filter(Car.id == car_id).first()
    if car_db is None:
        raise HTTPException(status_code=404, detail='Андай маалымат жок')

    db.add(car_db)
    db.commit()
    return {'message': 'Deleted'}