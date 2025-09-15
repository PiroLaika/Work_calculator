from pydantic import BaseModel, Field

from src.presale_block.cases.schemas import SCaseReturn, SCaseWithRootAreaReturn, SCaseWithCaseSetRootAreaReturn

class SPreSaleBase(BaseModel):
    name: str = Field(..., description="Название расчета")
    description: str | None = Field(None, description="Описание расчета")
    preset_id: int = Field(..., description="ID пресета расчета")

class SPreSaleBasicResponse(SPreSaleBase):
    id: int = Field(..., description="ID расчета")


class SPreSaleFullResponse(SPreSaleBase):
    id: int = Field(..., description="ID расчета")
    cases: list[SCaseReturn] = Field(..., description="Шкафы расчета")


class SPreSaleAdd(SPreSaleBase):
    pass

class SPreSaleUpdate(BaseModel):
    id: int = Field(..., description="ID расчета")
    name: str | None = Field(None, description="Название расчета")
    description: str | None = Field(None, description="Описание расчета")
    preset_id: int | None = Field(None, description="ID пресета расчета")

class SPreSaleFilter(BaseModel):
    id: int | None = Field(None, description="ID расчета")
    name: str | None = Field(None, description="Название расчета")

class SPreSaleWithRootAreaResponse(SPreSaleBase):
    id: int = Field(..., description="ID расчета")
    cases: list[SCaseWithRootAreaReturn] = Field(..., description="Шкафы расчета")

class SPreSaleWithCaseSetAndRootAreaResponse(SPreSaleBase):
    id: int = Field(..., description="ID расчета")
    cases: list[SCaseWithCaseSetRootAreaReturn] = Field(..., description="Шкафы расчета")
    