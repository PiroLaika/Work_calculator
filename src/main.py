from fastapi import FastAPI
from starlette.requests import Request
from starlette.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from src.users.router import router as router_users
from src.pages.router import router as router_pages
from src.projection.cases.router import router as router_cases
from src.projection.presales.router import router as router_presales
from src.projection.tag1.router import router as router_tag1
from src.projection.tag2.router import router as router_tag2

app = FastAPI()

app.mount('/static', StaticFiles(directory='src/static'), 'static')






app.include_router(router_users)
app.include_router(router_pages)
app.include_router(router_cases)
app.include_router(router_presales)
app.include_router(router_tag1)
app.include_router(router_tag2)

#uvicorn src.main:app --reload
#ssh dsse@192.168.1.52