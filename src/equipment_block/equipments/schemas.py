from pydantic import BaseModel, Field

from src.equipment_block.companys.schemas import SCompanyBasicResponse
from src.equipment_block.units.schemas import SUnitResponse
from src.equipment_block.types.schemas import STypeBasicResponse


class SEquipmentBase(BaseModel):
    art: str = Field(..., description="Артикул оборудования")
    name: str = Field(..., description="Название оборудования")
    

class SEquipmentBasicResponse(SEquipmentBase):
    id: int = Field(..., description="ID расчета")
    company_id: int = Field(..., description="ID компаниипроизводителя")
    unit_id: int = Field(..., description="ID едениц измерения")
    type_id: int = Field(..., description="ID типа")


class SEquipmentAdd(SEquipmentBase):
    company_id: int = Field(..., description="ID компаниипроизводителя")
    unit_id: int = Field(..., description="ID едениц измерения")
    type_id: int = Field(..., description="ID типа")


    
class SCharacteristicBase(BaseModel):   
    DI: int | None = Field(None, description="DI оборудования")
    DO: int | None = Field(None, description="DO оборудования")
    AI: int | None = Field(None, description="AI оборудования")
    AO: int | None = Field(None, description="AO оборудования")
    RTD: int | None = Field(None, description="RTD оборудования")
    AIR: int | None = Field(None, description="AIR оборудования")
    WT: int | None = Field(None, description="WT оборудования")
    protocol: str | None = Field(None, description="Протокол оборудования")

    PS: str | None = Field(None, description="Протокол оборудования")
    U: int | None = Field(None, description="DI оборудования")
    I: int | None = Field(None, description="DI оборудования")
    P: int | None = Field(None, description="DI оборудования")

    type: str | None = Field(None, description="Протокол оборудования")
    equipment_id: int = Field(..., description="ID оборудования")

class SCharacteristicOnly(BaseModel):   
    DI: int | None = Field(None, description="DI оборудования")
    DO: int | None = Field(None, description="DO оборудования")
    AI: int | None = Field(None, description="AI оборудования")
    AO: int | None = Field(None, description="AO оборудования")
    RTD: int | None = Field(None, description="RTD оборудования")
    AIR: int | None = Field(None, description="AIR оборудования")
    WT: int | None = Field(None, description="WT оборудования")
    protocol: str | None = Field(None, description="Протокол оборудования")

    PS: str | None = Field(None, description="Протокол оборудования")
    U: int | None = Field(None, description="DI оборудования")
    I: int | None = Field(None, description="DI оборудования")
    P: int | None = Field(None, description="DI оборудования")

class SCharacteristicResponse(SCharacteristicBase):
    id: int = Field(..., description="ID характеристик")
    
class SCharacteristicAdd(SCharacteristicBase):
    pass



class SEquipmentFullResponse(SEquipmentBasicResponse):
    company: SCompanyBasicResponse = Field(..., description="Производитель оборудования")
    unit: SUnitResponse = Field(..., description="Еденицы измерения")
    type: STypeBasicResponse = Field(..., description="Тип оборудования")
    characteristic: SCharacteristicResponse = Field(description="Характеристики оборудования")