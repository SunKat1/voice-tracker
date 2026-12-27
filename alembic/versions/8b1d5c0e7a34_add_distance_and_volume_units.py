"""add distance, pages, volume and steps units

Revision ID: 8b1d5c0e7a34
Revises: 2c70f496e62f
Create Date: 2026-12-27 14:00:00.000000

"""
from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = '8b1d5c0e7a34'
down_revision: Union[str, Sequence[str], None] = '2c70f496e62f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.drop_constraint('entries_unit_check', 'entries', type_='check')
    op.create_check_constraint(
        'entries_unit_check',
        'entries',
        "unit IN ('minutes', 'reps', 'km', 'pages', 'liters', 'steps')",
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('entries_unit_check', 'entries', type_='check')
    op.create_check_constraint(
        'entries_unit_check',
        'entries',
        "unit IN ('minutes', 'reps')",
    )
