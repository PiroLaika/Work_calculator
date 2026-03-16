from __future__ import annotations


from sqlalchemy.orm import Mapped, relationship
from src.database import Base, int_pk, str_null_true, str_uniq


class Property(Base):

    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    name: Mapped[str_uniq]
    description: Mapped[str_null_true]
    
    type_propertys: Mapped[list["TypeProperty"]] = relationship("TypeProperty", lazy="raise", back_populates="property", cascade="all, delete-orphan")  # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, description={self.description!r})"

