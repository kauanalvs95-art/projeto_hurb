"""seed usd currency

Revision ID: c7bb10af09af
Revises: 066957429efc
Create Date: 2026-12-12 19:06:50.209080

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c7bb10af09af'
down_revision: Union[str, Sequence[str], None] = '066957429efc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
