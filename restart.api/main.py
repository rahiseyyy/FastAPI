from fastapi import FastAPI
from routers import restaurant
from db.database import Base,engine

Base.metadata.create_all(bind=engine)

app=FastAPI()

#app.include_router(foods.router)
app.include_router(restaurant.router)

@app.get("/")
def read_root():
    return{"hello":"world"}
           