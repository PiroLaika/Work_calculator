from pydantic import BaseModel, Field



class SPropertyBase(BaseModel):
    name: str = Field(..., description="Наименование свойства")
    description: str | None = Field(None, description="Описание свойства")
    

class SPropertyBasicResponse(SPropertyBase):
    id: int = Field(..., description="ID свойства")


class SPropertyAdd(SPropertyBase):
    pass
