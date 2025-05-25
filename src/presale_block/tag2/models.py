from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column

from src.database import Base, int_pk, str_null_true



class Tag2(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    pos_name: Mapped[str]
    description: Mapped[str_null_true]

    tag1_id: Mapped[int] = mapped_column(ForeignKey("tag1s.id"), nullable=False)
    tag1: Mapped['Tag1'] = relationship("Tag1", lazy="raise", back_populates="tag2s") # type: ignore
    
    eq_sets: Mapped[list['EquipmentSet']] = relationship("EquipmentSet", lazy="raise", back_populates="tag2") # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, pos_name={self.pos_name!r}, description={self.description!r})"
