"""Create Post Table

Revision ID: c41973c95529
Revises: 
Create Date: 2026-01-06 15:10:29.457248

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c41973c95529'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "posts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("title", sa.String(), nullable=False)
        )
    pass

def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("posts")
    pass
