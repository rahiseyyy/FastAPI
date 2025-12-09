from fastapi import APIRouter,Depends
from schemas.food import Foods
from dependencies import connect_to_db
from sqlalchemy.orm import Session

food_router = APIRouter(prefix="/foods" , tags=["foods"])
#get
@food_router.get("/")
def get_all_foods():
    return {"message":""}
#get by id
@food_router.get("/")
def get_all_food_by_id(id:int):
    return {"message": ""}
#post
@food_router.post("/")
def get_all_food_by_id(new_food:Foods, dbs:Session=Depends(connect_to_db)):
    return {"message":""}
#put
@food_router.put("/")
def get_all_food_by_id(food : Foods):
    return {"message": ""}
#delete
@food_router.get("/")
def get_all_food_by_id(id:int):
    return {"message": ""}