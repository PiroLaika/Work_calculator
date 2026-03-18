import uvicorn

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from src.users.router import router as router_user
from src.pages.router import router as router_page
from src.presale_block.cases.router import router as router_case
from src.presale_block.presales.router import router as router_presale
from src.presale_block.areas.router import router as router_area
from src.presale_block.sets.router import router as router_set
from src.presale_block.set_patterns.router import router as router_set_pattern
from src.presale_block.preset.router import router as router_preset
from src.equipment_block.equipment.router import router as router_equipment
from src.equipment_block.company.router import router as router_company
from src.equipment_block.unit.router import router as router_unit
from src.equipment_block.type.router import router as router_type

from src.exception_handlers import setup_exeption_handlers


app = FastAPI(title="DSSE RnD")

app.mount('/static', StaticFiles(directory='src/static'), 'static')

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],  # Разрешенные origins
    allow_credentials=True,
    allow_methods=["*"],  # Разрешенные методы (GET, POST и т.д.)
    allow_headers=["*"],  # Разрешенные заголовки
)

setup_exeption_handlers(app)

@app.get("/test")
async def test():
    raise ValueError()  
    return 1

app.mount("/pages/site/static", StaticFiles(directory="Dsse-site2"), name="site-static")   # Сайта Руслана

app.include_router(router_user)
app.include_router(router_page)
app.include_router(router_case)
app.include_router(router_presale)
app.include_router(router_area)
app.include_router(router_set)
app.include_router(router_set_pattern)
app.include_router(router_preset)

app.include_router(router_equipment)
app.include_router(router_company)
app.include_router(router_unit)
app.include_router(router_type)






if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000)


