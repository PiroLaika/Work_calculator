from pydantic import BaseModel, Field

class SPreSaleAdd(BaseModel):
    presale_name: str = Field(..., description="Название расчета")
    presale_description: str = Field(None, description="Описание расчета")

class SPreSaleUpdate(BaseModel):
    id: int = Field(..., description="ID расчета")
    presale_name: str = Field(..., description="Название расчета")
    presale_description: str = Field(None, description="Описание расчета")
    

