from pydantic import BaseModel, Field



class SCharacteristicBase(BaseModel):
    art: str = Field(..., description="Артикул оборудования")
    name: str = Field(..., description="Название оборудования")
    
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

class SCharacteristicResponse(SCharacteristicBase):
    id: int = Field(..., description="ID расчета")
    
class SCharacteristicAdd(SCharacteristicBase):
    company_id: int = Field(..., description="ID компаниипроизводителя")
    unit_id: int = Field(..., description="ID едениц измерения")
    type_id: int = Field(..., description="ID типа")
