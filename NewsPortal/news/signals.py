from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from allauth.account.signals import user_signed_up
from .models import Post

@receiver(post_migrate)
def create_default_groups(sender, **kwargs):
    if sender.name == 'news':
        common_group, _ = Group.objects.get_or_create(name='common')
        authors_group, _ = Group.objects.get_or_create(name='authors')
        ct = ContentType.objects.get_for_model(Post)
        perms = Permission.objects.filter(content_type=ct, codename__in=['add_post', 'change_post'])
        for p in perms:
            authors_group.permissions.add(p)

@receiver(user_signed_up)
def add_user_to_common(request, user, **kwargs):
    common_group, _ = Group.objects.get_or_create(name='common')
    user.groups.add(common_group)
