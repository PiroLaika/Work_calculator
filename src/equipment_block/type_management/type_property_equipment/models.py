from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk



class EquipmentProperty(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    value: Mapped[str]

    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipments.id", ondelete="CASCADE"))

    property_id: Mapped[int] = mapped_column(ForeignKey("typepropertys.id", ondelete="CASCADE"))
    property: Mapped["TypeProperty"] = relationship("TypeProperty", lazy="raise") # type: ignore



