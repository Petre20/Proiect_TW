from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, SmallInteger
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class HabitSchedule(Base):
    __tablename__ = "habit_schedule"

    habit_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("habits.id", ondelete="CASCADE"),
        primary_key=True,
    )
    weekday: Mapped[int] = mapped_column(
        SmallInteger,
        primary_key=True,
    )

    __table_args__ = (
        CheckConstraint(
            "weekday BETWEEN 1 AND 7",
            name="weekday_range",
        ),
    )
