"""Create goals.

Revision ID: 0008
Revises: 0007
"""
from alembic import op
import sqlalchemy as sa


revision = "0008"
down_revision = "0007"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "goals",
        sa.Column("id", sa.BigInteger(), sa.Identity(), nullable=False),
        sa.Column("user_id", sa.BigInteger(), nullable=False),
        sa.Column("activity_type_id", sa.BigInteger(), nullable=True),
        sa.Column("habit_id", sa.BigInteger(), nullable=True),
        sa.Column("name", sa.String(150), nullable=False),
        sa.Column("target_value", sa.Numeric(10, 2), nullable=False),
        sa.Column("target_unit", sa.String(20), nullable=False),
        sa.Column("period", sa.String(20), nullable=False),
        sa.Column("start_date", sa.Date(), nullable=False),
        sa.Column("end_date", sa.Date(), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("true"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_goals")),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE", name=op.f("fk_goals_user_id_users")),
        sa.ForeignKeyConstraint(["activity_type_id", "user_id"], ["activity_types.id", "activity_types.user_id"], name="fk_goals_type_owner"),
        sa.ForeignKeyConstraint(["habit_id", "user_id"], ["habits.id", "habits.user_id"], name="fk_goals_habit_owner"),
        sa.CheckConstraint("btrim(name) <> ''", name=op.f("ck_goals_name_not_blank")),
        sa.CheckConstraint("target_value > 0 AND target_value <> 'NaN'", name=op.f("ck_goals_target_positive")),
        sa.CheckConstraint("activity_type_id IS NULL OR habit_id IS NULL", name=op.f("ck_goals_single_source")),
        sa.CheckConstraint("(habit_id IS NOT NULL AND target_unit = 'days') OR (habit_id IS NULL AND target_unit IN ('sessions', 'minutes', 'km'))", name=op.f("ck_goals_source_unit")),
        sa.CheckConstraint("target_unit = 'km' OR target_value = trunc(target_value)", name=op.f("ck_goals_whole_target")),
        sa.CheckConstraint("period IN ('daily', 'weekly', 'monthly', 'custom')", name=op.f("ck_goals_period_values")),
        sa.CheckConstraint("end_date IS NULL OR end_date >= start_date", name=op.f("ck_goals_date_range")),
        sa.CheckConstraint("period <> 'custom' OR end_date IS NOT NULL", name=op.f("ck_goals_custom_end_date")),
    )
    op.create_index("ix_goals_user_active", "goals", ["user_id", "is_active"])
    op.create_index("ix_goals_activity_type_id", "goals", ["activity_type_id"])
    op.create_index("ix_goals_habit_id", "goals", ["habit_id"])


def downgrade() -> None:
    op.drop_index("ix_goals_habit_id", table_name="goals")
    op.drop_index("ix_goals_activity_type_id", table_name="goals")
    op.drop_index("ix_goals_user_active", table_name="goals")
    op.drop_table("goals")
