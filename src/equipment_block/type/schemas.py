from pydantic import BaseModel, Field

class STypeBase(BaseModel):
    name: str = Field(..., description="Наименование типа")
    description: str | None = Field(None, description="Описание типа")
    group_id: int = Field(..., description="ID группы типа")
    
class STypeGroupBase(BaseModel):
    name: str = Field(..., description="Наименование группы")
    description: str | None = Field(None, description="Описание группы")

class SPropertyBase(BaseModel):
    name: str = Field(..., description="Наименование свойства")
    description: str | None = Field(None, description="Описание свойства")

class STypeGroupBasicResponse(STypeGroupBase):
    id: int = Field(..., description="ID группы")



class STypeGroupAdd(STypeGroupBase):
    pass


class STypeGroupUpdate(BaseModel):
    id: int = Field(..., description="ID группы")
    name: str | None = Field(None, description="Наименование группы")
    description: str | None = Field(None, description="Описание группы")

class STypeBasicResponse(STypeBase):
    id: int = Field(..., description="ID типа")

class SPropertyBasicResponse(SPropertyBase):
    id: int = Field(..., description="ID свойства")

class STypeFullResponse(STypeBase):
    id: int = Field(..., description="ID типа")
    group: STypeGroupBasicResponse = Field(..., description="Группа типа")

class STypeAdd(STypeBase):
    pass

class STypeUpdate(BaseModel):
    id: int = Field(..., description="ID типа")
    name: str | None = Field(None, description="Наименование типа")
    description: str | None = Field(None, description="Описание типа")
    group_id: int | None = Field(None, description="ID группы типа")

class STypeGroupBasicResponse(STypeGroupBase):
    id: int = Field(..., description="ID группы")

class STypeGroupFullResponse(STypeGroupBase):
    id: int = Field(..., description="ID группы")
    types: list[STypeBasicResponse] = Field(..., description="Типы входящие в группу")

class STypePropertyBase(BaseModel):
    property_id: int = Field(..., description="ID свойства")
    type_id: int = Field(..., description="ID типа")

    

class STypePropertyResponse(STypePropertyBase):
    id: int = Field(..., description="ID")


class STypePropertyAdd(STypePropertyBase):
    pass


class SPropertyAdd(SPropertyBase):
    pass

class SPropertyUpdate(BaseModel):
    id: int = Field(..., description="ID свойства")
    name: str | None = Field(None, description="Наименование свойства")
    description: str | None = Field(None, description="Описание свойства")

