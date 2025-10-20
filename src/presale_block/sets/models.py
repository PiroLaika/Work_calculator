from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column

from src.database import Base, int_pk, int_null_true, str_null_true

class Set(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    name: Mapped[str]
    pos_name: Mapped[str]
    quantity: Mapped[int] = mapped_column(default=1)

    area_id: Mapped[int] = mapped_column(ForeignKey("areas.id"), nullable=True)
    area: Mapped['Area'] = relationship("Area", lazy="raise", back_populates="sets") # type: ignore

    case_id: Mapped[int] = mapped_column(ForeignKey("cases.id"), nullable=True)
    case: Mapped['Case'] = relationship("Case", lazy="raise", back_populates="sets") # type: ignore

    set_equipments: Mapped[list["SetEquipment"]] = relationship("SetEquipment", lazy="raise")  # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, pos_name={self.pos_name!r}, quantity={self.quantity!r}, area_id={self.area_id}, case_id={self.case_id})"


class SetEquipment(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    set_id: Mapped[int] = mapped_column(ForeignKey("sets.id"))    
    quantity: Mapped[int]= mapped_column(nullable=False, default=1)
    description: Mapped[str_null_true]    

    DI: Mapped[int_null_true]
    DO: Mapped[int_null_true]
    AI: Mapped[int_null_true]
    AO: Mapped[int_null_true]
    RTD: Mapped[int_null_true]
    AIR: Mapped[int_null_true]
    WT: Mapped[int_null_true]
    protocol: Mapped[str_null_true]

    PS: Mapped[str_null_true]
    U: Mapped[int_null_true]
    I: Mapped[int_null_true]
    P: Mapped[int_null_true]
    type: Mapped[str_null_true]

    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipments.id"))
    equipment: Mapped['Equipment'] = relationship("Equipment", lazy="raise") # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, set_id={self.set_id}, equipment_id={self.equipment_id}, quantity={self.quantity!r})"