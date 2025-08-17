from pydantic import BaseModel, Field



class SEquipmentBase(BaseModel):
    art: str = Field(..., description="Артикул оборудования")
    name: str = Field(..., description="Название оборудования")
    

class SEquipmentBasicResponse(SEquipmentBase):
    id: int = Field(..., description="ID расчета")
    company_id: int = Field(..., description="ID компаниипроизводителя")
    unit_id: int = Field(..., description="ID едениц измерения")
    type_id: int = Field(..., description="ID типа")
    characteristics_id: int = Field(..., description="ID характеристик]")
    
class SEquipmentAdd(SEquipmentBase):
    company_id: int = Field(..., description="ID компаниипроизводителя")
    unit_id: int = Field(..., description="ID едениц измерения")
    type_id: int = Field(..., description="ID типа")
    characteristics_id: int = Field(..., description="ID характеристик]")