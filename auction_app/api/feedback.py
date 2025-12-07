from fastapi import HTTPException, Depends, APIRouter
from auction_app.db.models import Feedback
from auction_app.db.schema import  FeedbackSchema
from auction_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List




async def get_db():
    db = SessionLocal()
    try:
        yield  db
    finally:
        db.close()


feedback_router = APIRouter(prefix='/feedback', tags=['Feedback'])


@feedback_router.post('/', response_model=dict)
async def create_feedback(feedback: FeedbackSchema, db: Session = Depends(get_db)):
    feedback_db= Feedback(**feedback.dict())
    db.add(feedback_db)
    db.commit()
    db.refresh(feedback_db)
    return {'message': 'Saved'}


@feedback_router.delete('/{course_id}')
async def feedback_delete(feedback_id: int, db: Session = Depends(get_db)):
    feedback_db = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if feedback_db is None:
        raise HTTPException(status_code=404, detail='Андай маалымат жок')

    db.add(feedback_db)
    db.commit()
    return {'message': 'Deleted'}