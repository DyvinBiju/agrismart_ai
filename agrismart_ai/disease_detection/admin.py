from django.contrib import admin

from .models import PlantDiseaseInfo


@admin.register(PlantDiseaseInfo)
class PlantDiseaseInfoAdmin(admin.ModelAdmin):
    list_display = ["crop_name", "disease_name"]
    list_filter = ["crop_name"]
    search_fields = [
        "crop_name",
        "disease_name",
        "symptoms",
        "organic_treatment",
        "chemical_treatment",
    ]
