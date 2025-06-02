from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.database import Base,int_pk



class SetEquipment(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    set_id: Mapped[int] = mapped_column(ForeignKey("sets.id"))    
    quantity: Mapped[int]= mapped_column(default=1)

    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipments.id"))
    equipment: Mapped['Equipment'] = relationship("Equipment", lazy="raise") # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, set_id={self.set_id}, equipment_id={self.equipment_id}, quantity={self.quantity!r})"
