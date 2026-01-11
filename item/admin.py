from django.contrib import admin
from .models import Item, Category


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    exclude = ("created_by",)  # Hide created_by from the form
    list_display = ("name", "price", "category", "created_by", "is_sold")

    def save_model(self, request, obj, form, change):
        if not change:  # Only set created_by on creation, not on update
            obj.created_by = request.user
            print(request.user)
            print(obj.created_by)
            print(form)
            print(change)
        super().save_model(request, obj, form, change)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    exclude = ("created_by",)
    list_display = ("name", "created_by")

    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
            print(f"request: {request}, obj: {obj}")
        super().save_model(request, obj, form, change)
