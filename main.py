from fastapi import FastAPI
from products.urls import router
from products.urls import router as product_router
from users.router import router as user_router
from database import Base, engine
import products.models



app = FastAPI()

Base.metadat.create_all(bind=engine)

app.include_router(router=product_router,prefix='/products')
app.include_router(router=user_router)


@app.get('/')
async def index():
    return {'message': 'Home page'}


@app.get('/test')
async def index():
    return {'message': 'test'}