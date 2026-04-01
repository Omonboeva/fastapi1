from fastapi import APIRouter


router = APIRouter(prefix='/users')


@router.get('/')
async def users_list():
    return {'products': 'olma, anor, gilos'}

@router.get('/test')
async def products_list():
    return {'products': 'test'}