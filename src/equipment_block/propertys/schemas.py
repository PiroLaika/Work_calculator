from pydantic import BaseModel, Field



class SPropertyBase(BaseModel):
    name: str = Field(..., description="Наименование свойства")
    description: str | None = Field(None, description="Описание свойства")
    

class SPropertyBasicResponse(SPropertyBase):
    id: int = Field(..., description="ID свойства")


class SPropertyAdd(SPropertyBase):
    pass

class SPropertyUpdate(BaseModel):
    id: int = Field(..., description="ID свойства")
    name: str | None = Field(None, description="Наименование свойства")
    description: str | None = Field(None, description="Описание свойства")
