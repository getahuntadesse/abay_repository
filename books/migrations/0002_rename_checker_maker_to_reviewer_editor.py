"""
Rename checker -> reviewer and maker -> editor across books models.

IMPORTANT:
1. Adjust `dependencies` to your latest books migration name.
2. Run AFTER accounts 0003 (role data migration).
3. Test on a DB copy first.

This migration:
- Renames Book fields (checker_assigned, maker_assigned, etc.)
- Renames ReviewAssignment FKs (checker, maker)
- Renames CheckerReview model -> ReviewerReview and its table
- Renames RevisionRequest / EditorialDecision fields
- Updates status value awaiting_checker -> awaiting_reviewer in existing rows
- Updates notification/action type strings where stored
"""

from django.db import migrations, models
import django.db.models.deletion


def update_status_values(apps, schema_editor):
    Book = apps.get_model('books', 'Book')
    Book.objects.filter(status='awaiting_checker').update(status='awaiting_reviewer')
    # If you store action/notification type codes on related models, update them too
    try:
        BookActivity = apps.get_model('books', 'BookActivity')  # if exists
        BookActivity.objects.filter(action='checker_assigned').update(action='reviewer_assigned')
        BookActivity.objects.filter(action='maker_initial_review').update(action='editor_initial_review')
        BookActivity.objects.filter(action='maker_assigned_checker').update(action='editor_assigned_reviewer')
    except LookupError:
        pass


def reverse_status_values(apps, schema_editor):
    Book = apps.get_model('books', 'Book')
    Book.objects.filter(status='awaiting_reviewer').update(status='awaiting_checker')
    try:
        BookActivity = apps.get_model('books', 'BookActivity')
        BookActivity.objects.filter(action='reviewer_assigned').update(action='checker_assigned')
        BookActivity.objects.filter(action='editor_initial_review').update(action='maker_initial_review')
        BookActivity.objects.filter(action='editor_assigned_reviewer').update(action='maker_assigned_checker')
    except LookupError:
        pass


class Migration(migrations.Migration):

    dependencies = [
        ('books', '0001_initial'),  # <-- CHANGE to your latest books migration
        ('accounts', '0003_rename_roles_checker_maker'),
    ]

    operations = [
        # ----- Book field renames -----
        migrations.RenameField(
            model_name='book',
            old_name='checker_assigned',
            new_name='reviewer_assigned',
        ),
        migrations.RenameField(
            model_name='book',
            old_name='maker_assigned',
            new_name='editor_assigned',
        ),
        migrations.RenameField(
            model_name='book',
            old_name='checker_reviewed_at',
            new_name='reviewer_reviewed_at',
        ),
        migrations.RenameField(
            model_name='book',
            old_name='checker_score',
            new_name='reviewer_score',
        ),
        migrations.RenameField(
            model_name='book',
            old_name='maker_notes',
            new_name='editor_notes',
        ),

        # ----- ReviewAssignment field renames -----
        migrations.RenameField(
            model_name='reviewassignment',
            old_name='checker',
            new_name='reviewer',
        ),
        migrations.RenameField(
            model_name='reviewassignment',
            old_name='maker',
            new_name='editor',
        ),

        # ----- CheckerReview -> ReviewerReview -----
        migrations.RenameModel(
            old_name='CheckerReview',
            new_name='ReviewerReview',
        ),
        migrations.AlterModelTable(
            name='reviewerreview',
            table='reviewer_reviews',
        ),
        migrations.RenameField(
            model_name='reviewerreview',
            old_name='checker',
            new_name='reviewer',
        ),

        # ----- RevisionRequest -----
        migrations.RenameField(
            model_name='revisionrequest',
            old_name='maker_instructions',
            new_name='editor_instructions',
        ),
        # M2M field rename if present
        # migrations.RenameField(
        #     model_name='revisionrequest',
        #     old_name='re_review_checkers',
        #     new_name='re_review_reviewers',
        # ),

        # ----- EditorialDecision -----
        migrations.RenameField(
            model_name='editorialdecision',
            old_name='maker',
            new_name='editor',
        ),

        # ----- Status value data migration -----
        migrations.RunPython(update_status_values, reverse_status_values),
    ]
