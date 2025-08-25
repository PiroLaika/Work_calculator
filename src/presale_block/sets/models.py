from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column

from src.database import Base, int_pk



class Set(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    name: Mapped[str]
    pos_name: Mapped[str]
    quantity: Mapped[int] = mapped_column(default=1)

    area_id: Mapped[int] = mapped_column(ForeignKey("areas.id"), nullable=False)
    area: Mapped['Area'] = relationship("Area", lazy="raise", back_populates="sets") # type: ignore
    
    set_equipments: Mapped[list["SetEquipment"]] = relationship("SetEquipment", lazy="raise")  # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, pos_name={self.pos_name!r}, quantity={self.quantity!r})"

    