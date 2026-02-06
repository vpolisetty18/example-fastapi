"""Add Content COlumn to Post Table

Revision ID: 2a6a7bc1454a
Revises: c41973c95529
Create Date: 2026-01-06 15:43:16.249202

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2a6a7bc1454a'
down_revision: Union[str, Sequence[str], None] = 'c41973c95529'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "posts",
        sa.Column("content", sa.Text(), nullable=False)
        )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "content")
    pass
