from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Subcategory
from mysite.database.schema import SubCategoryInputSchema, SubCategoryOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

router = APIRouter(prefix='/subcategory',tags=['Subcategory'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/', response_model=SubCategoryOutSchema)
async def create_user(user: SubCategoryInputSchema, db: Session = Depends(get_db)):
    user_db = Subcategory(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@router.get('/', response_model=List[SubCategoryOutSchema])
async def list_users(db: Session = Depends(get_db)):
    return db.query(Subcategory).all()

@router.get('/{user_id}', response_model=SubCategoryOutSchema)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(Subcategory).filter(SubCategory.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Subcategory not found",status_code=404)
    return user_db

@router.put('/{user_id}', response_model=dict)
async def update_user(user_id: int, user: SubCategoryInputSchema, db: Session = Depends(get_db)):
    user_db = db.query(Subcategory).filter(SubCategory.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Subcategory not found",status_code=404)

    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'Subcategory был успешно изменен!'}

@router.delete('/{user_id}', response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(Subcategory).filter(SubCategory.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Subcategory not found",status_code=404)
    db.delete(user_db)
    db.commit()
    return {'message': 'Subcategory был успешно удален!'}