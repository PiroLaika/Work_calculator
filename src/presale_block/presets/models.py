from __future__ import annotations

from sqlalchemy import text
from sqlalchemy.orm import Mapped, relationship
from src.database import Base, int_pk, str_null_true



class Preset(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    name: Mapped[str]
    description: Mapped[str_null_true]    

    preset_equipment: Mapped[list["PresetEquipment"]] = relationship("PresetEquipment", lazy="raise")  # type: ignore   


    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, description={self.description!r})"
