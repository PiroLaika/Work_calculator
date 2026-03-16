from pydantic import BaseModel, Field



class SCompanyBase(BaseModel):
    short_name: str = Field(..., description="Сокращенное наименование компании", min_length=1, max_length=10)
    full_name: str = Field(..., description="Полное наименование компании", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание компании", max_length=80)
    

class SCompanyBasicResponse(SCompanyBase):
    id: int = Field(..., description="ID компании", ge=1)


class SCompanyAdd(SCompanyBase):
    pass


class SCompanyPATCH(BaseModel):
    id: int = Field(..., description="ID компании", ge=1)
    short_name: str | None = Field(None, description="Сокращенное наименование компании", min_length=1, max_length=10)
    full_name: str | None = Field(None, description="Полное наименование компании", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание компании", max_length=80)

class SCompanyPUT(SCompanyBase):
    id: int = Field(..., description="ID компании", ge=1)
