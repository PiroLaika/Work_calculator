from sqlalchemy import text
from sqlalchemy.orm import Mapped, mapped_column
from src.database import Base, str_uniq, int_pk


class User(Base):
    id: Mapped[int_pk]
    username: Mapped[str_uniq]
    first_name: Mapped[str]
    last_name: Mapped[str]    
    password: Mapped[str]
    role: Mapped[str]

    extend_existing = True

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id})"