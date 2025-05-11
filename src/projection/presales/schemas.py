from pydantic import BaseModel, Field, field_validator


class SPreSaleBase(BaseModel):
    name: str = Field(..., description="Название расчета")
    description: str | None = Field(None, description="Описание расчета")


class SPreSaleResponse(SPreSaleBase):
    id: int = Field(..., description="ID расчета")
    cases: list[int] = Field(..., description="Шкафы проекта")

    @field_validator('cases', mode='before')
    @classmethod
    def convert_cases_to_ids(cls, value):
        if value is None:
            return []
        if len(value) > 0 and hasattr(value[0], 'id'):
            return [case.id for case in value]

class SPreSaleAdd(SPreSaleBase):
    pass


class SPreSaleUpdate(SPreSaleBase):
    id: int = Field(..., description="ID расчета")


class SPreSaleFilter(BaseModel):
    id: int | None = Field(
        None,        
        description="ID расчета",
        example=[1, 2, 3]
    )
    name: str | None = Field(None, description="Название расчета")
