from fastapi import APIRouter, Request, Depends, UploadFile
from fastapi.templating import Jinja2Templates
import shutil

from src.users.router import get_me

router = APIRouter(prefix='/pages', tags=['Фронтенд'])
templates = Jinja2Templates(directory='src/templates')
site = Jinja2Templates(directory='Dsse-site2')

@router.get('/profile')
async def get_profile_html(request: Request, profile=Depends(get_me)):
    return templates.TemplateResponse(name='profile.html', context={'request': request, 'profile': profile})

@router.get('/register')
async def get_register_html(request: Request):
    return templates.TemplateResponse(name='register_form.html', context={'request': request})

@router.get('/login')
async def get_login_html(request: Request):
    return templates.TemplateResponse(name='login_form.html', context={'request': request})

@router.get('/main')
async def get_main_html(request: Request):
    return templates.TemplateResponse(name='main.html', context={'request': request})

@router.get('/presales')
async def get_presales_html(request: Request):
    return templates.TemplateResponse(name='presales/presales.html', context={'request': request})

@router.get('/test')
async def get_test_html(request: Request):
    return templates.TemplateResponse(name='test.html', context={'request': request})

@router.get('/purchases')
async def get_purchases_html(request: Request):
    return templates.TemplateResponse(name='purchases.html', context={'request': request})

@router.get('/references')
async def get_references_html(request: Request):
    return templates.TemplateResponse(name='references.html', context={'request': request})

@router.get('/templates')
async def get_templates_html(request: Request):
    return templates.TemplateResponse(name='templates.html', context={'request': request})

@router.get('/warehouse')
async def get_warehouse_html(request: Request):
    return templates.TemplateResponse(name='warehouse.html', context={'request': request})

@router.get('/site')
async def get_warehouse_html(request: Request):
    return site.TemplateResponse(name='index.html', context={'request': request})