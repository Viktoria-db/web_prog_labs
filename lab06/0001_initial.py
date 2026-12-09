from alembic import op
import sqlalchemy as sa
revision="0001_initial"; down_revision=None; branch_labels=None; depends_on=None
def upgrade():
    op.create_table("users", sa.Column("id",sa.Integer,primary_key=True), sa.Column("email",sa.String(320),nullable=False,unique=True), sa.Column("password_hash",sa.String(255),nullable=False), sa.Column("is_active",sa.Boolean,nullable=False,server_default=sa.true()), sa.Column("created_at",sa.DateTime(timezone=True),nullable=False))
    op.create_table("tasks", sa.Column("id",sa.Integer,primary_key=True), sa.Column("title",sa.String(120),nullable=False), sa.Column("description",sa.Text), sa.Column("status",sa.String(20),nullable=False), sa.Column("owner_id",sa.Integer,sa.ForeignKey("users.id"),nullable=False), sa.Column("created_at",sa.DateTime(timezone=True),nullable=False), sa.Column("updated_at",sa.DateTime(timezone=True),nullable=False))
    op.create_index("ix_tasks_owner_status","tasks",["owner_id","status"])
    op.create_table("idempotency_keys", sa.Column("key",sa.String(120),primary_key=True), sa.Column("response_json",sa.Text,nullable=False), sa.Column("created_at",sa.DateTime(timezone=True),nullable=False))
def downgrade():
    op.drop_table("idempotency_keys"); op.drop_index("ix_tasks_owner_status",table_name="tasks"); op.drop_table("tasks"); op.drop_table("users")
