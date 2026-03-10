from pydantic import BaseModel, Field



class SUnitBase(BaseModel):
    short_name: str = Field(..., description="Сокращенное наименование еденицы измерения")
    full_name: str = Field(..., description="Полное наименование еденицы измерения")

    

class SUnitResponse(SUnitBase):
    id: int = Field(..., description="ID еденицы измерения")


class SUnitAdd(SUnitBase):
    pass

class SUnitUpdate(BaseModel):
    id: int = Field(..., description="ID еденицы измерения")
    short_name: str | None = Field(None, description="Сокращенное наименование еденицы измерения")
    full_name: str | None = Field(None, description="Полное наименование еденицы измерения")