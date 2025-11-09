from django.db import models
from django.utils.translation import gettext_lazy as _
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
    category_name = models.CharField(
        max_length=30,
        unique=True,
        verbose_name=_("Название категории"),
        help_text=_("Введите уникальное название категории")
    )
    category_image = models.ImageField(
        upload_to='cat_image',
        verbose_name=_("Изображение категории"),
        help_text=_("Загрузите изображение для категории")
    )

    class Meta:
        verbose_name = _("Категория")
        verbose_name_plural = _("Категории")

    def __str__(self):
        return self.category_name

class Product(models.Model):
    product_name = models.CharField(
        max_length=100,
        verbose_name=_("Название товара"),
        help_text=_("Введите название товара, например 'Тостер'")
    )
    price = models.PositiveIntegerField(
        verbose_name=_("Цена"),
        help_text=_("Укажите цену в сомах")
    )
    phone_number = PhoneNumberField(
        region='KG',
        verbose_name=_("Телефон"),
        help_text=_("Введите номер телефона для связи")
    )
    product_image = models.ImageField(
        upload_to='images/',
        verbose_name=_("Изображение товара"),
        help_text=_("Загрузите изображение товара")
    )
    description = models.TextField(
        verbose_name=_("Описание"),
        help_text=_("Добавьте описание товара")
    )
    created_date = models.DateField(
        auto_now_add=True,
        verbose_name=_("Дата создания"),
        help_text=_("Дата добавления товара")
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name=_("Категория"),
        help_text=_("Выберите категорию товара")
    )

    class Meta:
        verbose_name = _("Товар")
        verbose_name_plural = _("Товары")

    def __str__(self):
        return self.product_name