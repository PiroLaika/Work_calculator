from pydantic import BaseModel, Field



class STypeBase(BaseModel):
    name: str = Field(..., description="Наименование типа", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание типа", max_length=80)
    group_id: int = Field(..., description="ID группы типа", ge=1)
    
class STypeBasicResponse(STypeBase):
    id: int = Field(..., description="ID типа", ge=1)

class STypeAdd(STypeBase):
    pass

class STypePUT(BaseModel):
    id: int = Field(..., description="ID типа", ge=1)
    name: str = Field(None, description="Наименование типа", min_length=1, max_length=30)
    description: str = Field(None, description="Описание типа", max_length=80)


class STypePATCH(BaseModel):
    id: int = Field(..., description="ID типа", ge=1)
    name: str | None = Field(None, description="Наименование типа", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание типа", max_length=80)





class STypeGroupBase(BaseModel):
    name: str = Field(..., description="Наименование группы", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание группы", max_length=80)

class STypeGroupBasicResponse(STypeGroupBase):
    id: int = Field(..., description="ID группы", ge=1)

class STypeGroupAdd(STypeGroupBase):
    pass

class STypeGroupPUT(STypeGroupBase):
    id: int = Field(..., description="ID группы", ge=1)

class STypeGroupPATCH(BaseModel):
    id: int = Field(..., description="ID группы", ge=1)
    name: str | None = Field(None, description="Наименование группы", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание группы", max_length=80)

class STypeGroupBasicResponse(STypeGroupBase):
    id: int = Field(..., description="ID группы", ge=1)

class STypeGroupFullResponse(STypeGroupBase):
    id: int = Field(..., description="ID группы", ge=1)
    types: list[STypeBasicResponse] = Field(..., description="Типы входящие в группу")





class SPropertyBase(BaseModel):
    name: str = Field(..., description="Наименование свойства", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание свойства", max_length=80)

class SPropertyBasicResponse(SPropertyBase):
    id: int = Field(..., description="ID свойства", ge=1)

class SPropertyAdd(SPropertyBase):
    pass

class SPropertyUpdate(BaseModel):
    id: int = Field(..., description="ID свойства", ge=1)
    name: str | None = Field(None, description="Наименование свойства", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание свойства", max_length=80)




class STypePropertyBase(BaseModel):
    property_id: int = Field(..., description="ID свойства", ge=1)
    type_id: int = Field(..., description="ID типа", ge=1)


class STypePropertyResponse(STypePropertyBase):
    id: int = Field(..., description="ID", ge=1)


class STypePropertyAdd(STypePropertyBase):
    pass
