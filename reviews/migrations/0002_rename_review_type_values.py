from django.db import migrations


def forwards(apps, schema_editor):
    # If QualityReview or similar stores review_type as text
    try:
        QualityReview = apps.get_model('reviews', 'QualityReview')
        QualityReview.objects.filter(review_type='checker').update(review_type='reviewer')
        QualityReview.objects.filter(review_type='maker').update(review_type='editor')
    except LookupError:
        pass


def backwards(apps, schema_editor):
    try:
        QualityReview = apps.get_model('reviews', 'QualityReview')
        QualityReview.objects.filter(review_type='reviewer').update(review_type='checker')
        QualityReview.objects.filter(review_type='editor').update(review_type='maker')
    except LookupError:
        pass


class Migration(migrations.Migration):
    dependencies = [
        ('reviews', '0001_initial'),  # adjust if needed
    ]
    operations = [
        migrations.RunPython(forwards, backwards),
    ]
