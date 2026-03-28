from fastapi import APIRouter, Request, Depends, UploadFile
from fastapi.templating import Jinja2Templates
import shutil
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
import os
#from src.users.router import get_me

router = APIRouter(prefix='/pages', tags=['Фронтенд'])
templates = Jinja2Templates(directory='src/templates')
site = Jinja2Templates(directory='Dsse-site2')

@router.get('/profile')
async def get_profile_html(request: Request):#, profile=Depends(get_me)):
    return templates.TemplateResponse(name='profile.html', context={'request': request})#, 'profile': profile})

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

@router.get('/references/equipment')
async def get_references_equipment_html(request: Request):
    return templates.TemplateResponse(name='references/equipment.html', context={'request': request})

@router.get('/references/company')
async def get_references_company_html(request: Request):
    return templates.TemplateResponse(name='references/company.html', context={'request': request})

@router.get('/references/unit')
async def get_references_unit_html(request: Request):
    return templates.TemplateResponse(name='references/unit.html', context={'request': request})

@router.get('/references/type')
async def get_references_type_html(request: Request):
    return templates.TemplateResponse(name='references/type.html', context={'request': request})

@router.get('/patterns/presets')
async def get_templates_html(request: Request):
    return templates.TemplateResponse(name='patterns/presets.html', context={'request': request})

@router.get('/warehouse')
async def get_warehouse_html(request: Request):
    return templates.TemplateResponse(name='warehouse.html', context={'request': request})

SITE_DIR = "Dsse-site2"
@router.get('/site')
async def get_site_html(request: Request):
    # Читаем HTML и исправляем пути
    with open(os.path.join(SITE_DIR, "index.html"), 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    # Исправляем относительные пути
    html_content = html_content.replace('src="', 'src="/pages/site/')
    html_content = html_content.replace('href="', 'href="/pages/site/')
    
    
    return HTMLResponse(html_content)

@router.get('/site/{path:path}')
async def serve_site_file(path: str):
    file_path = os.path.join(SITE_DIR, path)
    if os.path.isfile(file_path):
        return FileResponse(file_path)
    return FileResponse(os.path.join(SITE_DIR, "index.html"))