from typing import Any

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Column
from crispy_forms.layout import Layout
from crispy_forms.layout import Row
from django import forms
from django.utils.translation import gettext_lazy as _

from .models import FarmingActivity


class FarmingActivityForm(forms.ModelForm):
    """Crispy Bootstrap 5 form for logging and editing farming activities."""

    class Meta:
        model = FarmingActivity
        fields = [
            "crop_name",
            "activity_type",
            "activity_date",
            "quantity_notes",
            "cost_inr",
            "notes",
        ]
        widgets = {
            "crop_name": forms.TextInput(
                attrs={"placeholder": _("e.g. Paddy, Banana, Pepper")},
            ),
            "activity_date": forms.DateInput(
                attrs={"type": "date"},
            ),
            "quantity_notes": forms.TextInput(
                attrs={"placeholder": _("e.g. 25 kg NPK or 400 kg yield")},
            ),
            "cost_inr": forms.NumberInput(
                attrs={"step": "0.01", "min": "0", "placeholder": _("e.g. 1250.00")},
            ),
            "notes": forms.Textarea(
                attrs={"rows": 3, "placeholder": _("Field observations or remarks")},
            ),
        }

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_tag = False
        self.helper.layout = Layout(
            Row(
                Column("crop_name", css_class="col-md-6 mb-3"),
                Column("activity_type", css_class="col-md-6 mb-3"),
            ),
            Row(
                Column("activity_date", css_class="col-md-4 mb-3"),
                Column("quantity_notes", css_class="col-md-4 mb-3"),
                Column("cost_inr", css_class="col-md-4 mb-3"),
            ),
            "notes",
        )
