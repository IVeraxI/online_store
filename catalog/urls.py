from django.urls import path

from catalog.views import contacts, home, product_create, product_detail

app_name = "catalog"

urlpatterns = [
    path("", home, name="home"),
    path("contacts/", contacts, name="contacts"),
    path("products/<int:pk>/", product_detail, name="product_detail"),
    path("products/create/", product_create, name="product_create"),
]
