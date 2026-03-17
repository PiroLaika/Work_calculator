from pydantic import BaseModel, Field

from src.equipment_block.company.schemas import SCompanyBasicResponse
from src.equipment_block.unit.schemas import SUnitBasicResponse
from src.equipment_block.type_management.type.schemas import STypeBasicResponse


class SEquipmentBase(BaseModel):
    art: str = Field(..., description="Артикул оборудования", max_length=20)
    name: str = Field(..., description="Название оборудования", min_length=1, max_length=50)
    company_id: int = Field(..., description="ID компаниипроизводителя", ge=1)
    unit_id: int = Field(..., description="ID едениц измерения", ge=1)
    type_id: int = Field(..., description="ID типа", ge=1)

class SEquipmentPATCH(BaseModel):
    id: int = Field(..., description="ID расчета")
    art: str | None = Field(None, description="Артикул оборудования", max_length=20)
    name: str | None = Field(None, description="Название оборудования", min_length=1, max_length=50)
    company_id: int | None = Field(None, description="ID компаниипроизводителя", ge=1)
    unit_id: int | None = Field(None, description="ID едениц измерения", ge=1)
    type_id: int | None = Field(None, description="ID типа", ge=1)

class SEquipmentPUT(SEquipmentBase):
    id: int = Field(..., description="ID расчета", ge=1)

class SEquipmentBasicResponse(SEquipmentBase):
    id: int = Field(..., description="ID расчета", ge=1)
 
    popularity: int = Field(..., description="Количество использований", ge=1)

class SEquipmentAdd(SEquipmentBase):
    pass

class SCharacteristicBase(BaseModel):   
    DI: int | None = Field(None, description="DI оборудования",ge=0, le=100)
    DO: int | None = Field(None, description="DO оборудования",ge=0, le=100)
    AI: int | None = Field(None, description="AI оборудования",ge=0, le=100)
    AO: int | None = Field(None, description="AO оборудования",ge=0, le=100)
    RTD: int | None = Field(None, description="RTD оборудования",ge=0, le=100)
    AIR: int | None = Field(None, description="AIR оборудования",ge=0, le=100)
    WT: int | None = Field(None, description="WT оборудования",ge=0, le=100)
    protocol: str | None = Field(None, description="Протокол оборудования", max_length=10)

    PS: str | None = Field(None, description="AC/DC", max_length=10)
    U: int | None = Field(None, description="DI оборудования")
    I: int | None = Field(None, description="DI оборудования")
    P: int | None = Field(None, description="DI оборудования")
    type: str | None = Field(None, description="Звезда, треугольник", max_length=10)

    

class SCharacteristicResponse(SCharacteristicBase):
    id: int = Field(..., description="ID характеристик", ge=1)
    equipment_id: int = Field(..., description="ID оборудования", ge=1)

class SCharacteristicAdd(SCharacteristicBase):
    pass

class SCharacteristicUpdate(SCharacteristicBase):
    pass

class SEquipmentCharacteristicOnlyResponse(SEquipmentBasicResponse):
    characteristic: SCharacteristicAdd | None = Field(description="Характеристики оборудования")
    

class SEquipmentFullResponse(SEquipmentBasicResponse):
    company: SCompanyBasicResponse = Field(..., description="Производитель оборудования")
    unit: SUnitBasicResponse = Field(..., description="Еденицы измерения")
    type: STypeBasicResponse = Field(..., description="Тип оборудования")  # type: ignore
    characteristic: SCharacteristicResponse | None = Field(None, description="Характеристики оборудования")

class SEquipmenUpdate(BaseModel):
    id: int = Field(..., description="ID расчета", ge=1)
    art: str | None = Field(None, description="Артикул оборудования", max_length=20)
    name: str | None = Field(None, description="Название оборудования", min_length=1, max_length=50)
    company_id: int | None = Field(None, description="ID компаниипроизводителя", ge=1)
    unit_id: int | None = Field(None, description="ID едениц измерения", ge=1)
    type_id: int | None = Field(None, description="ID типа", ge=1)
    characteristic: SCharacteristicUpdate | None = Field(None, description="Характеристики оборудования")

class SEquipmentWithCharacteristicAdd(SEquipmentAdd):
    characteristic: SCharacteristicBase | None = Field(description="Характеристики оборудования")

class SEquipmentWithCharacteristicUpdate(SEquipmentPATCH):
    characteristic: SCharacteristicUpdate | None = Field(description="Характеристики оборудования")