from pydantic import BaseModel, Field

from src.equipment_block.equipment.schemas import SEquipmentFullResponse


class SSetBase(BaseModel):
    name: str = Field(
        ..., description="Название сборки оборудования", min_length=1, max_length=30
    )
    pos_name: str = Field(
        ..., description="Позиционное обозначение оборудования", max_length=10
    )
    quantity: int = Field(1, description="Количество сборок")
    area_id: int | None = Field(
        None, description="ID зоны, в которую входит сборка оборудование", ge=1
    )
    case_id: int | None = Field(
        None, description="ID шкафа, в которую входит сборка оборудование", ge=1
    )


class SSetInCaseAdd(BaseModel):
    name: str = Field(
        ..., description="Название сборки оборудования", min_length=1, max_length=30
    )
    pos_name: str = Field(
        ..., description="Позиционное обозначение оборудования", max_length=10
    )
    quantity: int = Field(1, description="Количество сборок")
    case_id: int | None = Field(
        None, description="ID шкафа, в которую входит сборка оборудование", ge=1
    )


class SSetInAreaAdd(BaseModel):
    name: str = Field(
        ..., description="Название сборки оборудования", min_length=1, max_length=30
    )
    pos_name: str = Field(
        ..., description="Позиционное обозначение оборудования", max_length=10
    )
    quantity: int = Field(1, description="Количество сборок")
    area_id: int | None = Field(
        None, description="ID зоны, в которую входит сборка оборудование", ge=1
    )


class SSetPUT(BaseModel):
    id: int = Field(..., description="ID сборки оборудования", ge=1)
    name: str = Field(
        ..., description="Название сборки оборудования", min_length=1, max_length=30
    )
    pos_name: str = Field(
        ..., description="Позиционное обозначение оборудования", max_length=10
    )
    quantity: int = Field(..., description="Количество сборок")


class SSetPATCH(BaseModel):
    id: int = Field(..., description="ID сборки оборудования", ge=1)
    name: str | None = Field(
        None, description="Название сборки оборудования", min_length=1, max_length=30
    )
    pos_name: str | None = Field(
        None, description="Позиционное обозначение оборудования", max_length=10
    )
    quantity: int | None = Field(None, description="Количество сборок")


class SSetBasicResponse(SSetBase):
    id: int = Field(..., description="ID сборки оборудования", ge=1)


class SSetEquipmentBase(BaseModel):

    set_id: int = Field(..., description="ID сборки", ge=1)
    equipment_id: int = Field(..., description="ID оборудования", ge=1)
    quantity: int = Field(1, description="Количество оборудования")
    description: str | None = Field(
        None, description="Описание строки оборудования", max_length=80
    )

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
    set_id: int = Field(..., description="ID сборки", ge=1)
    equipment_id: int = Field(..., description="ID оборудования", ge=1)
    quantity: int = Field(1, description="Количество оборудования")
    description: str | None = Field(
        None, description="Описание строки оборудования", max_length=80
    )


class SSetEquipmentBasicResponse(SSetEquipmentBase):
    id: int = Field(..., description="ID", ge=1)


class SSetEquipmentForPresaleResponse(SSetEquipmentBase):
    id: int = Field(..., description="ID", ge=1)
    equipment: SEquipmentFullResponse = Field(..., description="Оборудование")


class SSetEquipmentPUT(BaseModel):
    id: int = Field(..., description="ID", ge=1)
    equipment_id: int = Field(..., description="ID оборудования", ge=1)
    quantity: int = Field(1, description="Количество оборудования")
    description: str | None = Field(
        None, description="Описание строки оборудования", max_length=80
    )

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

class SSetEquipmentPATCH(BaseModel):
    id: int = Field(..., description="ID", ge=1)
    equipment_id: int | None = Field(None, description="ID оборудования", ge=1)
    quantity: int | None = Field(1, description="Количество оборудования")
    description: str | None = Field(
        None, description="Описание строки оборудования", max_length=80
    )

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


class SSetFullResponse(SSetBase):
    id: int = Field(..., description="ID сборки оборудования", ge=1)
    set_equipments: list[SSetEquipmentForPresaleResponse] = Field(
        ..., description="Оборудование сборки"
    )


