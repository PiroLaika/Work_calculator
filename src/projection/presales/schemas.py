from pydantic import BaseModel, Field

class SPreSale(BaseModel):
    id: int = Field(..., description="ID расчета")
    presale_name: str = Field(..., description="Название расчета")
    presale_description: str = Field(..., description="Описание расчета")
    cases: str = Field(..., description="Шкафы проекта")

class SPreSaleAdd(BaseModel):
    presale_name: str = Field(..., description="Название расчета")
    presale_description: str = Field(None, description="Описание расчета")

class SPreSaleUpdate(BaseModel):
    id: int = Field(..., description="ID расчета")
    presale_name: str = Field(..., description="Название расчета")
    presale_description: str = Field(None, description="Описание расчета")
    
class SPreSaleByFilter(BaseModel):
    id: int | None = Field(None, description="ID расчета")
    presale_name: str | None = Field(None, description="Название расчета")
    presale_description: str | None = Field(None, description="Описание расчета")
    cases: str | None = Field(None, description="Шкафы проекта")