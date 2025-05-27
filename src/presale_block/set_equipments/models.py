from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from src.database import Base



class SetEquipment(Base):
    __table_args__ = {'extend_existing': True}

    set_id: Mapped[int] = mapped_column(ForeignKey("sets.id"), primary_key=True)
    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipments.id"), primary_key=True)
    quantity: Mapped[int]= mapped_column(default=1)

    def __repr__(self):
        return f"{self.__class__.__name__}(set_id={self.set_id}, equipment_id={self.equipment_id}, quantity={self.quantity!r})"
