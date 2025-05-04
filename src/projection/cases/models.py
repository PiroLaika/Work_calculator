from sqlalchemy import text, ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk



class Case(Base):
    id: Mapped[int_pk]
    short_name: Mapped[str]
    full_name: Mapped[str]
    presale_id: Mapped[int] = mapped_column(ForeignKey("presale.id"), nullable=False)
    
    presale: Mapped["Base.PreSale"] = relationship("PreSale", back_populates="cases")
    extend_existing = True


    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, short_name={self.short_name!r})"
