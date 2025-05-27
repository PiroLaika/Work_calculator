from pydantic import BaseModel, Field



class STypeBase(BaseModel):
    name: str = Field(..., description="Сокращенное наименование еденицы измерения")
    description: str | None = Field(None, description="Описание компании")
    group_id: int = Field(..., description="ID типа")
    

class STypeBasicResponse(STypeBase):
    id: int = Field(..., description="ID еденицы измерения")


class STypeAdd(STypeBase):
    pass
