from pydantic import BaseModel, Field




class SCase(BaseModel):
    id: int = Field(None, description="ID шкафа")
    case_short_name: str = Field(None, description="Сокращенное название шкафа")
    case_full_name: str = Field(None, description="Полное название шкафа")

    

