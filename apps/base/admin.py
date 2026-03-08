from django.contrib import admin
from apps.base.models import Settings


@admin.register(Settings)
class SettingsAdmin(admin.ModelAdmin):
    list_display = ["key", "title", "is_public", "updated_at"]
    list_filter = ["is_public"]
    search_fields = ["key", "title", "description"]
    ordering = ["key"]
