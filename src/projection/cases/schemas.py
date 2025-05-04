from pydantic import BaseModel, Field


class SCaseBase(BaseModel):

    case_short_name: str = Field(..., description="Сокращенное название шкафа")
    case_full_name: str = Field(..., description="Полное название шкафа")




class SCaseUpdate(SCaseBase):
    id: int = Field(..., description="ID шкафа")

    

