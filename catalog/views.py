from django.shortcuts import render


def home(request):
    """Отображает главную страницу интернет-магазина."""
    return render(request, "catalog/home.html")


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
