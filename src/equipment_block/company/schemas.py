from pydantic import BaseModel, Field



class SCompanyBase(BaseModel):
    short_name: str = Field(..., description="Сокращенное наименование компании")
    full_name: str = Field(..., description="Полное наименование компании")
    description: str | None = Field(None, description="Описание компании")
    

class SCompanyBasicResponse(SCompanyBase):
    id: int = Field(..., description="ID компании")


class SCompanyAdd(SCompanyBase):
    pass


class SCompanyUpdate(BaseModel):
    id: int = Field(..., description="ID компании")
    short_name: str | None = Field(None, description="Сокращенное наименование компании")
    full_name: str | None = Field(None, description="Полное наименование компании")
    description: str | None = Field(None, description="Описание компании")