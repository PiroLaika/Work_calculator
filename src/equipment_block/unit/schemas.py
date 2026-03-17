from pydantic import BaseModel, Field



class SUnitBase(BaseModel):
    short_name: str = Field(..., description="Сокращенное наименование еденицы измерения", min_length=1, max_length=10)
    full_name: str = Field(..., description="Полное наименование еденицы измерения", min_length=1, max_length=30)

    

class SUnitBasicResponse(SUnitBase):
    id: int = Field(..., description="ID еденицы измерения", ge=1)


class SUnitAdd(SUnitBase):
    pass

class SUnitPUT(SUnitBase):
    id: int = Field(..., description="ID еденицы измерения", ge=1)


class SUnitPATCH(BaseModel):
    id: int = Field(..., description="ID еденицы измерения", ge=1)
    short_name: str | None = Field(None, description="Сокращенное наименование еденицы измерения", min_length=1, max_length=10)
    full_name: str | None = Field(None, description="Полное наименование еденицы измерения", min_length=1, max_length=30)