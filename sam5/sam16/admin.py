from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Product, Category

@admin.register(Category)
class CategoryAdmin(TranslationAdmin):
    list_display = ('category_name',)

@admin.register(Product)
class ProductAdmin(TranslationAdmin):
    list_display = ('product_name', 'price', 'category', 'created_date')

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }