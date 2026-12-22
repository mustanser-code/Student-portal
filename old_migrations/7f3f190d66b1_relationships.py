from alembic import op
import sqlalchemy as sa

revision = '7f3f190d66b1'
down_revision = '611ace78f38d'
branch_labels = None
depends_on = None







def upgrade() -> None:
    op.add_column(
        'courses',
        sa.Column('teacher_id', sa.Integer(), nullable=False)
    )

    op.create_foreign_key(
        'fk_courses_teacher',
        'courses',
        'teachers',
        ['teacher_id'],
        ['id']
    )

    op.add_column(
        'enrollment',
        sa.Column('course_id', sa.Integer(), nullable=False)
    )

    op.create_unique_constraint(
        'uq_student_course',
        'enrollment',
        ['student_id', 'course_id']
    )

    op.create_foreign_key(
        'fk_enrollment_course',
        'enrollment',
        'courses',
        ['course_id'],
        ['course_id']
    )

    op.create_foreign_key(
        'fk_enrollment_student',
        'enrollment',
        'student',
        ['student_id'],
        ['id']
    )

    op.drop_column('enrollment', 'teacher_id')


def downgrade() -> None:
    pass