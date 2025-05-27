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

    tag2_id: Mapped[int] = mapped_column(ForeignKey("tag2s.id"), nullable=False)
    tag2: Mapped['Tag2'] = relationship("Tag2", lazy="raise", back_populates="sets") # type: ignore
    
    equipments: Mapped[list["Equipment"]] = relationship("Equipment", lazy="raise", secondary="setequipments")  # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, pos_name={self.pos_name!r}, quantity={self.quantity!r})"

    