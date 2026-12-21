# Generated migration: rename roles checker->reviewer, maker->editor
from django.db import migrations


def forwards(apps, schema_editor):
    User = apps.get_model('accounts', 'CustomUser')
    User.objects.filter(role='checker').update(role='reviewer')
    User.objects.filter(role='maker').update(role='editor')


def backwards(apps, schema_editor):
    User = apps.get_model('accounts', 'CustomUser')
    User.objects.filter(role='reviewer').update(role='checker')
    User.objects.filter(role='editor').update(role='maker')


class Migration(migrations.Migration):
    dependencies = [
        ('accounts', '0002_customuser_bank_account_name_and_more'),  # adjust if your 0002 name differs
    ]

    operations = [
        migrations.RunPython(forwards, backwards),
    ]
