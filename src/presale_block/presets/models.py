from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk, str_null_true



class Preset(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    name: Mapped[str]
    description: Mapped[str_null_true]    

    preset_equipment: Mapped[list["PresetEquipment"]] = relationship("PresetEquipment", lazy="raise")  # type: ignore   


    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, description={self.description!r})"


class PresetEquipment(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    preset_id: Mapped[int] = mapped_column(ForeignKey("presets.id"))    
    type_property_id: Mapped[int] = mapped_column(ForeignKey("typepropertys.id"))

    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipments.id"))
    equipment: Mapped['Equipment'] = relationship("Equipment", lazy="raise") # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, preset_id={self.preset_id}, type_property_id={self.type_property_id}, equipment_id={self.equipment_id})"
