from alembic import op
import sqlalchemy as sa


revision = '002_add_email_codes'
down_revision = '001_initial_migration'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'email_codes',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('email', sa.String(length=100), nullable=False),
        sa.Column('code', sa.String(length=6), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('expires_at', sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint('id', name=op.f('pk_email_codes'))
    )
    op.create_index(op.f('ix_email_codes_email'), 'email_codes', ['email'], unique=False)
    op.create_index(op.f('ix_email_codes_id'), 'email_codes', ['id'], unique=False)


def downgrade():
    op.drop_index(op.f('ix_email_codes_id'), table_name='email_codes')
    op.drop_index(op.f('ix_email_codes_email'), table_name='email_codes')
    op.drop_table('email_codes')
