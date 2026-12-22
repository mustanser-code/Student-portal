
"""Convert student phone and registration number to strings.

Revision ID: 611ace78f38d
Revises:
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql


revision = "611ace78f38d"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:

    # Convert phone from INTEGER to VARCHAR(20)
    op.alter_column(
        "student",
        "phone",
        existing_type=mysql.INTEGER(),
        type_=sa.String(length=20),
        existing_nullable=False,
        existing_server_default=None
    )

    # Convert registration_no from INTEGER to VARCHAR(20)
    op.alter_column(
        "student",
        "registration_no",
        existing_type=mysql.INTEGER(),
        type_=sa.String(length=20),
        existing_nullable=False,
        existing_server_default=None
    )


def downgrade() -> None:

    # Reverse registration_no conversion
    op.alter_column(
        "student",
        "registration_no",
        existing_type=sa.String(length=20),
        type_=mysql.INTEGER(),
        existing_nullable=False,
        existing_server_default=None
    )

    # Reverse phone conversion
    op.alter_column(
        "student",
        "phone",
        existing_type=sa.String(length=20),
        type_=mysql.INTEGER(),
        existing_nullable=False,
        existing_server_default=None
    )
