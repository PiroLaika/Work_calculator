from pydantic import BaseModel, Field



class STypePropertyBase(BaseModel):
    property_id: int = Field(..., description="ID свойства")
    type_id: int = Field(..., description="ID типа")

    

class STypePropertyResponse(STypePropertyBase):
    id: int = Field(..., description="ID")


class STypePropertyAdd(STypePropertyBase):
    pass
