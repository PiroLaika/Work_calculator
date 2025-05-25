from pydantic import BaseModel, Field

from src.presale_block.cases.schemas import SCaseReturn

class SPreSaleBase(BaseModel):
    name: str = Field(..., description="Название расчета")
    description: str | None = Field(None, description="Описание расчета")


class SPreSaleBasicResponse(SPreSaleBase):
    id: int = Field(..., description="ID расчета")


class SPreSaleFullResponse(SPreSaleBase):
    id: int = Field(..., description="ID расчета")
    cases: list[SCaseReturn] = Field(..., description="Шкафы расчета")


class SPreSaleAdd(SPreSaleBase):
    pass


class SPreSaleUpdate(SPreSaleBase):
    id: int = Field(..., description="ID расчета")


class SPreSaleFilter(BaseModel):
    id: int | None = Field(None, description="ID расчета", example=[1, 2, 3])
    name: str | None = Field(None, description="Название расчета")
