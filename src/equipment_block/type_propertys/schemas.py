from pydantic import BaseModel, Field



class STypePropertyBase(BaseModel):
    property_id: int = Field(..., description="ID свойства")
    type_id: int = Field(..., description="ID типа")
    value: str = Field(..., description="Значение")
    

class STypePropertyBasicResponse(STypePropertyBase):
    pass


class STypePropertyAdd(STypePropertyBase):
    pass
