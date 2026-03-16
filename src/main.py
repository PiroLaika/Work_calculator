import uvicorn

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from src.users.router import router as router_users
from src.pages.router import router as router_pages
from src.presale_block.cases.router import router as router_cases
from src.presale_block.presales.router import router as router_presales
from src.presale_block.areas.router import router as router_area
from src.presale_block.sets.router import router as router_set
from src.presale_block.set_patterns.router import router as router_set_patterns
from src.presale_block.presets.router import router as router_presets
from src.equipment_block.equipment.router import router as router_equipment
from src.equipment_block.company.router import router as router_company
from src.equipment_block.unit.router import router as router_unit
from src.equipment_block.type_management.type.router import router as router_type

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

app.include_router(router_users)
app.include_router(router_pages)
app.include_router(router_cases)
app.include_router(router_presales)
app.include_router(router_area)
app.include_router(router_set)
app.include_router(router_set_patterns)
app.include_router(router_presets)

app.include_router(router_equipment)
app.include_router(router_company)
app.include_router(router_unit)
app.include_router(router_type)






if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000)


#uvicorn src.main:app --reload
#ssh dsse@192.168.1.52