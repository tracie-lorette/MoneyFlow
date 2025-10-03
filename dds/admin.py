from django.contrib import admin
from .models import Status, Type, Category, Subcategory, Record

admin.site.register(Status)
admin.site.register(Type)
admin.site.register(Category)
admin.site.register(Subcategory)

@admin.register(Record)
class RecordAdmin(admin.ModelAdmin):
    list_display = ("created_at", "status", "type", "category", "subcategory", "amount")
    list_filter = ("status", "type", "category")
    search_fields = ("comment",)
