from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from src.database import Base, int_pk



class Characteristic(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]

    DI: Mapped[int]
    DO: Mapped[int]
    AI: Mapped[int]
    AO: Mapped[int]
    RTD: Mapped[int]
    AIR: Mapped[int]
    WT: Mapped[int]
    protocol: Mapped[str]

    PS: Mapped[str]
    U: Mapped[int]
    I: Mapped[int]
    P: Mapped[int]
    type: Mapped[str]


    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipments.id"), nullable=False)

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, DI={self.DI}, DO={self.DO}, AI={self.AI}, AO={self.AO}, RTD={self.RTD}, AIR={self.AIR}, WT={self.WT}, protocol={self.protocol!r}, PS={self.PS!r}, U={self.U}, I={self.I}, P={self.P}, type={self.type!r}, equipment_id={self.equipment_id})"
