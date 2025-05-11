from pydantic import BaseModel, Field


class SCaseBase(BaseModel):
    short_name: str = Field(..., description="Сокращенное название шкафа")
    full_name: str = Field(..., description="Полное название шкафа")

class SCaseAdd(SCaseBase):
    pass

class SCaseReturn(SCaseBase):
    id: int = Field(..., description="ID шкафа")

class SCase(BaseModel):
    id: int | None = Field(None, description="ID шкафа")
    short_name: str | None = Field(None, description="Сокращенное название шкафа")
    full_name: str | None = Field(None, description="Полное название шкафа")



