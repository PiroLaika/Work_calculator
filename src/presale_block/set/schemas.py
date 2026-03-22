from pydantic import BaseModel, Field

from src.equipment_block.equipment.schemas import SEquipmentFullResponse


class SSetBase(BaseModel):
    name: str = Field(..., description="Название сборки оборудования")
    pos_name: str = Field(..., description="Позиционное обозначение оборудования")
    quantity: int = Field(1, description="Количество сборок")
    area_id: int | None = Field(
        None, description="ID зоны, в которую входит сборка оборудование"
    )
    case_id: int | None = Field(
        None, description="ID шкафа, в которую входит сборка оборудование"
    )


class SSetInCaseAdd(BaseModel):
    name: str = Field(..., description="Название сборки оборудования")
    pos_name: str = Field(..., description="Позиционное обозначение оборудования")
    quantity: int = Field(1, description="Количество сборок")
    case_id: int | None = Field(
        None, description="ID шкафа, в которую входит сборка оборудование"
    )


class SSetInAreaAdd(BaseModel):
    name: str = Field(..., description="Название сборки оборудования")
    pos_name: str = Field(..., description="Позиционное обозначение оборудования")
    quantity: int = Field(1, description="Количество сборок")
    area_id: int | None = Field(
        None, description="ID зоны, в которую входит сборка оборудование"
    )


class SSetUpdate(BaseModel):
    id: int = Field(..., description="ID сборки оборудования")
    name: str | None = Field(None, description="Название сборки оборудования")
    pos_name: str | None = Field(
        None, description="Позиционное обозначение оборудования"
    )
    quantity: int | None = Field(None, description="Количество сборок")
    area_id: int | None = Field(
        None, description="ID зоны, в которую входит сборка оборудование"
    )
    case_id: int | None = Field(
        None, description="ID шкафа, в которую входит сборка оборудование"
    )


class SSetEquipmentBase(BaseModel):

    set_id: int = Field(..., description="ID сборки")
    equipment_id: int = Field(..., description="ID оборудования")
    quantity: int = Field(1, description="Количество оборудования")
    description: str | None = Field(None, description="Описание строки оборудования")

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


class SSetEquipmentAdd(BaseModel):
    set_id: int = Field(..., description="ID сборки")
    equipment_id: int = Field(..., description="ID оборудования")
    quantity: int = Field(1, description="Количество оборудования")
    description: str | None = Field(None, description="Описание строки оборудования")


class SSetEquipmentBasicReturn(SSetEquipmentBase):
    id: int = Field(..., description="ID")


class SSetEquipmentReturnForPresale(SSetEquipmentBase):
    id: int = Field(..., description="ID")
    equipment: SEquipmentFullResponse = Field(..., description="Оборудование")


class SSetEquipmentUpdate(BaseModel):
    id: int = Field(..., description="ID")
    equipment_id: int | None = Field(None, description="ID оборудования")
    quantity: int | None = Field(None, description="Количество оборудования")


class SSetFullResponse(SSetBase):
    id: int = Field(..., description="ID сборки оборудования")
    set_equipments: list[SSetEquipmentReturnForPresale] = Field(
        ..., description="Оборудование сборки"
    )


class SSetBasicReturn(SSetBase):
    id: int = Field(..., description="ID сборки оборудования")
