from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("company", "position", "location", "status", "application_date", "user")
    list_filter = ("status", "application_date")
    search_fields = ("company", "position", "location")
