from pydantic import BaseModel, Field



class STypeGroupBase(BaseModel):
    name: str = Field(..., description="Наименование группы")
    description: str | None = Field(None, description="Описание группы")

    

class STypeGroupBasicResponse(STypeGroupBase):
    id: int = Field(..., description="ID группы")


class STypeGroupAdd(STypeGroupBase):
    pass

class STypeGroupUpdate(BaseModel):
    id: int = Field(..., description="ID группы")
    name: str | None = Field(None, description="Наименование группы")
    description: str | None = Field(None, description="Описание группы")