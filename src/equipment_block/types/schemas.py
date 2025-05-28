from pydantic import BaseModel, Field

from src.equipment_block.propertys.schemas import SPropertyBasicResponse
from src.equipment_block.equipments.schemas import SEquipmentBasicResponse
from src.equipment_block.type_groups.schemas import STypeGroupBasicResponse

class STypeBase(BaseModel):
    name: str = Field(..., description="Сокращенное наименование еденицы измерения")
    description: str | None = Field(None, description="Описание компании")
    group_id: int = Field(..., description="ID типа")
    

class STypeBasicResponse(STypeBase):
    id: int = Field(..., description="ID еденицы измерения")

class STypeFullResponse(STypeBase):
    id: int = Field(..., description="ID еденицы измерения")
#    propertys: list[SPropertyBasicResponse] = Field(..., description="Свойства типа оборудования")
#    equipments: list[SEquipmentBasicResponse] = Field(..., description="Оборудование входящее в тип")
#    group: STypeGroupBasicResponse = Field(..., description="Группа тип")

class STypeAdd(STypeBase):
    pass
