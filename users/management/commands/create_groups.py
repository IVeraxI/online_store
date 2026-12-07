from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Создает группы Модератор продуктов и Контент-менеджер с необходимыми правами"

    def handle(self, *args, **options):
        moderator_group, _ = Group.objects.get_or_create(name="Модератор продуктов")
        unpublish_perm = Permission.objects.get(
            codename="can_unpublish_product",
            content_type__app_label="catalog",
        )
        delete_product_perm = Permission.objects.get(
            codename="delete_product",
            content_type__app_label="catalog",
        )
        moderator_group.permissions.set([unpublish_perm, delete_product_perm])

        content_manager_group, _ = Group.objects.get_or_create(name="Контент-менеджер")
        blog_perms = Permission.objects.filter(
            content_type__app_label="blog",
            codename__in=[
                "add_blogpost",
                "change_blogpost",
                "delete_blogpost",
                "view_blogpost",
            ],
        )
        content_manager_group.permissions.set(blog_perms)

        self.stdout.write(
            self.style.SUCCESS("Группы «Модератор продуктов» и «Контент-менеджер» успешно настроены.")
        )
