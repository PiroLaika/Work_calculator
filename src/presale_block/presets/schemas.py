from pydantic import BaseModel, Field

class SPresetBase(BaseModel):
    name: str = Field(..., description="Название пресета")
    description: str | None = Field(None, description="Описание пресета")

class SPresetAdd(SPresetBase):
    pass

class SPresetReturn(SPresetBase):
    id: int = Field(..., description="ID пресета")

class SPreSetBasicResponse(SPresetReturn):
    id: int = Field(..., description="ID пресета")