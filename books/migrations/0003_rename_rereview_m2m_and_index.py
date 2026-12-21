from django.db import migrations, models


def fix_related_reviews_column(apps, schema_editor):
    conn = schema_editor.connection
    table = 'editorial_decisions_related_reviews'
    with conn.cursor() as cur:
        cols = [c.name for c in conn.introspection.get_table_description(cur, table)]
        if 'checkerreview_id' in cols and 'reviewerreview_id' not in cols:
            cur.execute("ALTER TABLE %s RENAME COLUMN checkerreview_id TO reviewerreview_id" % table)


class Migration(migrations.Migration):
    dependencies = [('books', '0002_rename_checker_maker_to_reviewer_editor')]
    operations = [
        migrations.RenameField(model_name='revisionrequest', old_name='re_review_checkers', new_name='re_review_reviewers'),
        migrations.RunPython(fix_related_reviews_column, migrations.RunPython.noop),
        migrations.RenameIndex(model_name='reviewassignment', new_name='review_assi_reviewe_6659d1_idx', old_name='review_assi_checker_fb2424_idx'),
        migrations.SeparateDatabaseAndState(state_operations=[
            migrations.RemoveIndex(model_name='reviewassignment', name='review_assi_reviewe_6659d1_idx'),
            migrations.AddIndex(model_name='reviewassignment', index=models.Index(fields=['reviewer', 'status'], name='review_assi_reviewe_6659d1_idx')),
        ]),
    ]
