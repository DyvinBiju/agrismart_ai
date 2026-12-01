from django.contrib import admin

from .models import FarmingActivity


@admin.register(FarmingActivity)
class FarmingActivityAdmin(admin.ModelAdmin):
    list_display = [
        "farmer",
        "crop_name",
        "activity_type",
        "activity_date",
        "quantity_notes",
        "cost_inr",
        "created_at",
    ]
    list_filter = ["activity_type", "activity_date"]
    search_fields = ["farmer__username", "crop_name", "quantity_notes", "notes"]
    date_hierarchy = "activity_date"
    readonly_fields = ["created_at"]
