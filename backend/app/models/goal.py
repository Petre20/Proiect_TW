from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger, Boolean, CheckConstraint, Date, DateTime, ForeignKey,
    ForeignKeyConstraint, Identity, Index, Numeric, String, func, text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Goal(Base):
    __tablename__ = "goals"

    id: Mapped[int] = mapped_column(BigInteger, Identity(), primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id", ondelete="CASCADE"))
    activity_type_id: Mapped[int | None] = mapped_column(BigInteger)
    habit_id: Mapped[int | None] = mapped_column(BigInteger)
    name: Mapped[str] = mapped_column(String(150))
    target_value: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    target_unit: Mapped[str] = mapped_column(String(20))
    period: Mapped[str] = mapped_column(String(20))
    start_date: Mapped[date] = mapped_column(Date)
    end_date: Mapped[date | None] = mapped_column(Date)
    is_active: Mapped[bool] = mapped_column(Boolean, server_default=text("true"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        ForeignKeyConstraint(
            ["activity_type_id", "user_id"], ["activity_types.id", "activity_types.user_id"],
            name="fk_goals_type_owner",
        ),
        ForeignKeyConstraint(
            ["habit_id", "user_id"], ["habits.id", "habits.user_id"],
            name="fk_goals_habit_owner",
        ),
        CheckConstraint("btrim(name) <> ''", name="name_not_blank"),
        CheckConstraint("target_value > 0 AND target_value <> 'NaN'", name="target_positive"),
        CheckConstraint("activity_type_id IS NULL OR habit_id IS NULL", name="single_source"),
        CheckConstraint(
            "(habit_id IS NOT NULL AND target_unit = 'days') OR "
            "(habit_id IS NULL AND target_unit IN ('sessions', 'minutes', 'km'))",
            name="source_unit",
        ),
        CheckConstraint(
            "target_unit = 'km' OR target_value = trunc(target_value)", name="whole_target",
        ),
        CheckConstraint("period IN ('daily', 'weekly', 'monthly', 'custom')", name="period_values"),
        CheckConstraint("end_date IS NULL OR end_date >= start_date", name="date_range"),
        CheckConstraint("period <> 'custom' OR end_date IS NOT NULL", name="custom_end_date"),
        Index("ix_goals_user_active", "user_id", "is_active"),
        Index("ix_goals_activity_type_id", "activity_type_id"),
        Index("ix_goals_habit_id", "habit_id"),
    )
