from django.contrib import admin
from .models import Brand, Category, Technique


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    search_fields = ["title"]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ["title"]


@admin.register(Technique)
class TechniqueAdmin(admin.ModelAdmin):
    search_fields = ["title"]
    list_filter = ["brand", "category", "color"]