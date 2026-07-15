from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import BigInteger, String, ForeignKey
from app.core.base import Base


class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    position: Mapped[str] = mapped_column(String(255), nullable=False)
    department_id: Mapped[int] = mapped_column(
        ForeignKey("departments.id"),
        nullable=False
    )

    department: Mapped["Department"] = relationship( # noqa
        back_populates="employees"
    )

    created_requests: Mapped[list["Request"]] = relationship( # noqa
        foreign_keys="Request.author_id",
        back_populates="author"
    )

    assigned_requests: Mapped[list["Request"]] = relationship( # noqa
        foreign_keys="Request.executor_id",
        back_populates="executor",
    )
