from sqlalchemy import text
from sqlalchemy.orm import Mapped, mapped_column
from src.database import Base, str_uniq, int_pk, str_null_true, datetime_null_true


class User(Base):
    id: Mapped[int_pk]
    login: Mapped[str_uniq]
    first_name: Mapped[str]
    last_name: Mapped[str]
    password_hash: Mapped[str]    
    role: Mapped[str]
    
    refresh_token_hash: Mapped[str_null_true]
    refresh_token_expires_at: Mapped[datetime_null_true]

    extend_existing = True

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id})"
