from fastapi import FastAPI
from products.urls import router
from products.urls import router as product_router
from users.router import router as user_router


app = FastAPI()

app.include_router(router=product_router)
app.include_router(router=user_router)

app.include_router(router=router)
@app.get('/')
async def index():
    return {'message': 'Home page'}


@app.get('/test')
async def index():
    return {'message': 'test'}