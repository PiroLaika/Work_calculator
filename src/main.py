from fastapi import FastAPI
from starlette.requests import Request
from starlette.responses import RedirectResponse

from src.users.router import router as router_users
from src.pages.router import router as router_pages
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount('/static', StaticFiles(directory='src/static'), 'static')






app.include_router(router_users)
app.include_router(router_pages)

#uvicorn src.main:app --reload
#ssh dsse@192.168.1.52