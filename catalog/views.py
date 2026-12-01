from decimal import Decimal, InvalidOperation

from django.shortcuts import get_object_or_404, redirect, render

from catalog.models import Category, Product


def home(request):
    """Отображает главную страницу со списком всех товаров."""
    products = Product.objects.all()
    context = {"products": products}
    return render(request, "catalog/home.html", context)


def product_detail(request, pk):
    """Отображает страницу с подробной информацией о товаре."""
    product = get_object_or_404(Product, pk=pk)
    context = {"product": product}
    return render(request, "catalog/product_detail.html", context)


def product_create(request):
    """Отображает форму создания нового товара и сохраняет его в БД."""
    categories = Category.objects.all()
    context = {"categories": categories}

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        description = request.POST.get("description", "").strip()
        price_raw = request.POST.get("price", "").strip()
        category_id = request.POST.get("category")
        image = request.FILES.get("image")

        errors = []
        if not name:
            errors.append("Укажите наименование товара.")
        if not description:
            errors.append("Укажите описание товара.")

        price = None
        if not price_raw:
            errors.append("Укажите цену товара.")
        else:
            try:
                price = Decimal(price_raw)
                if price <= 0:
                    errors.append("Цена должна быть больше нуля.")
            except InvalidOperation:
                errors.append("Введите корректное числовое значение цены.")

        category = Category.objects.filter(pk=category_id).first()
        if not category:
            errors.append("Выберите корректную категорию.")

        if not errors:
            Product.objects.create(
                name=name,
                description=description,
                price=price,
                category=category,
                image=image,
            )
            return redirect("catalog:home")

        context.update(
            {
                "errors": errors,
                "form_data": {
                    "name": name,
                    "description": description,
                    "price": price_raw,
                    "category": category_id,
                },
            }
        )

    return render(request, "catalog/product_form.html", context)


def contacts(request):
    """Отображает страницу контактов и обрабатывает форму обратной связи."""
    context = {}
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        message = request.POST.get("message")
        print(f"Сообщение от {name} ({phone}): {message}")
        context["success_message"] = f"Спасибо, {name}! Ваше сообщение получено."

    return render(request, "catalog/contacts.html", context)
