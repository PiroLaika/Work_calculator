from pydantic import BaseModel, Field



class STypeGroupBase(BaseModel):
    name: str = Field(..., description="Сокращенное наименование еденицы измерения")
    description: str | None = Field(None, description="Описание компании")

    

class STypeGroupBasicResponse(STypeGroupBase):
    id: int = Field(..., description="ID еденицы измерения")


class STypeGroupAdd(STypeGroupBase):
    pass
