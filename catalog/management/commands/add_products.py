from django.core.management import call_command
from django.core.management.base import BaseCommand

from catalog.models import Category, Product


class Command(BaseCommand):
    help = "Очищает БД и загружает тестовые категории и продукты из фикстур"

    def handle(self, *args, **kwargs):
        Product.objects.all().delete()
        Category.objects.all().delete()

        call_command("loaddata", "categories_fixture.json")
        call_command("loaddata", "products_fixture.json")

        self.stdout.write(
            self.style.SUCCESS("Данные успешно загружены из фикстур")
        )