from django.contrib import admin

from .models import CropInfo


@admin.register(CropInfo)
class CropInfoAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "scientific_name",
        "ideal_n",
        "ideal_p",
        "ideal_k",
        "ideal_ph_min",
        "ideal_ph_max",
        "season",
    ]
    list_filter = ["season"]
    search_fields = ["name", "scientific_name", "season"]
