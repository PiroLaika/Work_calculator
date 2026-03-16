from pydantic import BaseModel, Field

class SPropertyBase(BaseModel):
    name: str = Field(..., description="Наименование свойства", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание свойства", max_length=80)

class SPropertyBasicResponse(SPropertyBase):
    id: int = Field(..., description="ID свойства", ge=1)

class SPropertyAdd(SPropertyBase):
    pass

class SPropertyUpdate(BaseModel):
    id: int = Field(..., description="ID свойства", ge=1)
    name: str | None = Field(None, description="Наименование свойства", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание свойства", max_length=80)

