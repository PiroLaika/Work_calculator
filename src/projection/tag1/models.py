from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column

from src.database import Base, int_pk, str_null_true



class Tag1(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    pos_name: Mapped[str]
    description: Mapped[str_null_true]

    case_id: Mapped[int] = mapped_column(ForeignKey("cases.id"), nullable=False)
    case: Mapped['Case'] = relationship("Case", lazy="raise", back_populates="tag1s") # type: ignore
    

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, description={self.description!r})"
