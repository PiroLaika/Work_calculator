from pydantic import BaseModel, Field

from src.equipment_block.company.schemas import SCompanyBasicResponse
from src.equipment_block.unit.schemas import SUnitResponse
from src.equipment_block.type.schemas import STypeBasicResponse


class SEquipmentBase(BaseModel):
    art: str = Field(..., description="Артикул оборудования")
    name: str = Field(..., description="Название оборудования")
    company_id: int = Field(..., description="ID компаниипроизводителя")
    unit_id: int = Field(..., description="ID едениц измерения")
    type_id: int = Field(..., description="ID типа")

class SEquipmentPATCH(BaseModel):
    id: int = Field(..., description="ID расчета")
    art: str | None = Field(None, description="Артикул оборудования")
    name: str | None = Field(None, description="Название оборудования")
    company_id: int | None = Field(None, description="ID компаниипроизводителя")
    unit_id: int | None = Field(None, description="ID едениц измерения")
    type_id: int | None = Field(None, description="ID типа")

class SEquipmentPUT(SEquipmentBase):
    id: int = Field(..., description="ID расчета")

class SEquipmentBasicResponse(SEquipmentBase):
    id: int = Field(..., description="ID расчета")
 
    popularity: int = Field(..., description="Количество использований")

class SEquipmentAdd(SEquipmentBase):
    pass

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
    type: str | None = Field(None, description="Звезда, треугольник")

    

class SCharacteristicResponse(SCharacteristicBase):
    id: int = Field(..., description="ID характеристик")
    equipment_id: int = Field(..., description="ID оборудования")

class SCharacteristicAdd(SCharacteristicBase):
    pass

class SCharacteristicUpdate(SCharacteristicBase):
    equipment_id: int = Field(..., description="ID оборудования")

class SEquipmentCharacteristicOnlyResponse(SEquipmentBasicResponse):
    characteristic: SCharacteristicAdd | None = Field(description="Характеристики оборудования")
    

class SEquipmentFullResponse(SEquipmentBasicResponse):
    company: SCompanyBasicResponse = Field(..., description="Производитель оборудования")
    unit: SUnitResponse = Field(..., description="Еденицы измерения")
    type: STypeBasicResponse = Field(..., description="Тип оборудования")  # type: ignore
    characteristic: SCharacteristicResponse | None = Field(None, description="Характеристики оборудования")

class SEquipmenUpdate(BaseModel):
    id: int = Field(..., description="ID расчета")
    art: str | None = Field(None, description="Артикул оборудования")
    name: str | None = Field(None, description="Название оборудования")
    company_id: int | None = Field(None, description="ID компаниипроизводителя")
    unit_id: int | None = Field(None, description="ID едениц измерения")
    type_id: int | None = Field(None, description="ID типа")
    characteristic: SCharacteristicUpdate | None = Field(None, description="Характеристики оборудования")

class SEquipmentWithCharacteristicAdd(SEquipmentAdd):
    characteristic: SCharacteristicBase | None = Field(description="Характеристики оборудования")

class SEquipmentWithCharacteristicUpdate(SEquipmentPATCH):
    characteristic: SCharacteristicUpdate | None = Field(description="Характеристики оборудования")