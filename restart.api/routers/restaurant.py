from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from dependencies import get_db
from models.restaurant import Restaurant
from schemas.restaurant_schema import RestaurantCreate

router=APIRouter(
    prefix="/restaurant",
    tags=["Restaurant"]
)

@router.get("/")
def get_all_restaurant(db:Session=Depends(get_db)):
    return {"message":""}

@router.post ("/")
def create_restaurant(rest:RestaurantCreate,db:Session=Depends(get_db)):
    val=Restaurant(
        restaurant_name=rest.restaurant_name,
        location=rest.location,
        contact_person=rest.contact_person,
        phone=rest.phone
    )
    db.add(val)
    db.commit()
    db.refresh(val)
    return val
