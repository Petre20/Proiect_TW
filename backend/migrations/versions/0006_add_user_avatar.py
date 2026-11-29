"""Add the profile picture key to users.

Revision ID: 0006
Revises: 0005
"""
from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa


revision: str = "0006"
down_revision: str | Sequence[str] | None = "0005"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("users", sa.Column("avatar_key", sa.Text(), nullable=True))
    op.create_check_constraint(
        op.f("ck_users_avatar_key_not_blank"), "users", "avatar_key IS NULL OR btrim(avatar_key) <> ''"
    )


def downgrade() -> None:
    op.drop_constraint(op.f("ck_users_avatar_key_not_blank"), "users", type_="check")
    op.drop_column("users", "avatar_key")
