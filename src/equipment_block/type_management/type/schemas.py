from pydantic import BaseModel, Field



class STypeBase(BaseModel):
    name: str = Field(..., description="Наименование типа", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание типа", max_length=80)
    group_id: int = Field(..., description="ID группы типа", ge=1)
    
class STypeBasicResponse(STypeBase):
    id: int = Field(..., description="ID типа", ge=1)

class STypeAdd(STypeBase):
    pass

class STypePUT(STypeBase):
    id: int = Field(..., description="ID типа", ge=1)

class STypePATCH(BaseModel):
    id: int = Field(..., description="ID типа", ge=1)
    name: str | None = Field(None, description="Наименование типа", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание типа", max_length=80)
    group_id: int | None = Field(None, description="ID группы типа", ge=1)
