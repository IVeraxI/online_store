from django import forms
from django.core.exceptions import ValidationError

from catalog.models import Product

FORBIDDEN_WORDS = (
    "казино",
    "криптовалюта",
    "крипта",
    "биржа",
    "дешево",
    "бесплатно",
    "обман",
    "полиция",
    "радар",
)


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ("name", "description", "image", "category", "price")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = "form-check-input"
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs["class"] = "form-select"
            else:
                field.widget.attrs["class"] = "form-control"

    def _validate_forbidden_words(self, value, field_label):
        if value:
            lower_value = value.lower()
            for word in FORBIDDEN_WORDS:
                if word in lower_value:
                    raise ValidationError(
                        f"{field_label} не может содержать запрещенное слово «{word}»."
                    )
        return value

    def clean_name(self):
        name = self.cleaned_data.get("name")
        return self._validate_forbidden_words(name, "Наименование")

    def clean_description(self):
        description = self.cleaned_data.get("description")
        return self._validate_forbidden_words(description, "Описание")

    def clean_price(self):
        price = self.cleaned_data.get("price")
        if price is not None and price < 0:
            raise ValidationError(
                "Цена продукта не может быть отрицательной. Укажите значение не меньше 0."
            )
        return price

    def clean_image(self):
        image = self.cleaned_data.get("image")
        if image and hasattr(image, "content_type"):
            allowed_types = ("image/jpeg", "image/png")
            max_size = 5 * 1024 * 1024  # 5 МБ
            if image.content_type not in allowed_types:
                raise ValidationError(
                    "Недопустимый формат файла. Загрузите изображение в формате JPEG или PNG."
                )
            if image.size > max_size:
                raise ValidationError(
                    "Размер изображения не должен превышать 5 МБ."
                )
        return image
