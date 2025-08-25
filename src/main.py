import uvicorn

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates

from src.users.router import router as router_users
from src.pages.router import router as router_pages
from src.presale_block.cases.router import router as router_cases
from src.presale_block.presales.router import router as router_presales
from src.presale_block.tag1.router import router as router_tag1
from src.presale_block.tag2.router import router as router_tag2
from src.presale_block.sets.router import router as router_set
from src.presale_block.set_equipments.router import router as router_set_equipment
from src.presale_block.set_patterns.router import router as router_set_patterns
from src.presale_block.pattern_types.router import router as router_pattern_types
from src.presale_block.presets.router import router as router_presets
from src.presale_block.preset_equipments.router import router as router_preset_equipments

from src.equipment_block.equipments.router import router as router_equipments
from src.equipment_block.companys.router import router as router_companys
from src.equipment_block.units.router import router as router_units
from src.equipment_block.types.router import router as router_types
from src.equipment_block.type_groups.router import router as router_type_groups
from src.equipment_block.propertys.router import router as router_propertys
from src.equipment_block.type_propertys.router import router as router_type_propertys


app = FastAPI()

app.mount('/static', StaticFiles(directory='src/static'), 'static')

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],  # Разрешенные origins
    allow_credentials=True,
    allow_methods=["*"],  # Разрешенные методы (GET, POST и т.д.)
    allow_headers=["*"],  # Разрешенные заголовки
)

app.include_router(router_users)
app.include_router(router_pages)
app.include_router(router_cases)
app.include_router(router_presales)
app.include_router(router_tag1)
app.include_router(router_tag2)
app.include_router(router_set)
app.include_router(router_set_equipment)
app.include_router(router_set_patterns)
app.include_router(router_pattern_types)
app.include_router(router_presets)
app.include_router(router_preset_equipments)

app.include_router(router_equipments)
app.include_router(router_companys)
app.include_router(router_units)
app.include_router(router_types)
app.include_router(router_type_groups)
app.include_router(router_propertys)
app.include_router(router_type_propertys)

if __name__ == "__main__":
    uvicorn.run("src.main:app --reload", host="0.0.0.0")


#uvicorn src.main:app --reload
#ssh dsse@192.168.1.52