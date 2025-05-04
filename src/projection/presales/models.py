from sqlalchemy import text
from sqlalchemy.orm import Mapped, relationship
from src.database import Base, int_pk, str_null_true



class PreSale(Base):
    id: Mapped[int_pk]
    presale_name: Mapped[str]
    presale_description: Mapped[str_null_true]
    
    cases: Mapped[list["Base.Case"]] = relationship("Case", back_populates="PreSale")
    extend_existing = True


    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, presale_name={self.presale_name!r})"
