"""Create Profile records for existing User objects.

This data migration ensures that every user has an associated Profile,
matching the behaviour of the post_save signal used for new users.

Run as part of normal migrations so existing installations are brought up to
date automatically.
"""

from django.db import migrations


def create_profiles(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Profile = apps.get_model('users', 'Profile')
    for user in User.objects.all():
        Profile.objects.get_or_create(user=user)


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_profiles, reverse_code=migrations.RunPython.noop),
    ]
