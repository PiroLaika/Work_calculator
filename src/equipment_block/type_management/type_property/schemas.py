from pydantic import BaseModel, Field


class STypePropertyBase(BaseModel):
    property_id: int = Field(..., description="ID свойства", ge=1)
    type_id: int = Field(..., description="ID типа", ge=1)

    

class STypePropertyResponse(STypePropertyBase):
    id: int = Field(..., description="ID", ge=1)


class STypePropertyAdd(STypePropertyBase):
    pass

