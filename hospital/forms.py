import re

from django import forms
from django.utils import timezone

from .models import Appointment, ContactEnquiry, Doctor

MOBILE_RE = re.compile(r"^[6-9]\d{9}$")


def normalise_mobile(value):
    digits = re.sub(r"[\s\-+()]", "", value or "")
    if digits.startswith("91") and len(digits) == 12:
        digits = digits[2:]
    if not MOBILE_RE.match(digits):
        raise forms.ValidationError("Enter a valid 10-digit Indian mobile number.")
    return digits


class BootstrapMixin:
    def _style(self):
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) else "form-control"
            field.widget.attrs.setdefault("class", css)
            if not isinstance(field.widget, (forms.Select, forms.DateInput)):
                field.widget.attrs.setdefault("placeholder", field.label)


class AppointmentForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["patient_name", "mobile", "email", "department", "doctor",
                  "preferred_date", "preferred_time", "message"]
        widgets = {
            "preferred_date": forms.DateInput(attrs={"type": "date"}),
            "message": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["doctor"].queryset = Doctor.objects.filter(is_active=True)
        self.fields["department"].empty_label = "Select department"
        self.fields["doctor"].empty_label = "Select doctor"
        self._style()

    def clean_mobile(self):
        return normalise_mobile(self.cleaned_data["mobile"])

    def clean_preferred_date(self):
        date = self.cleaned_data["preferred_date"]
        if date < timezone.localdate():
            raise forms.ValidationError("Preferred date cannot be in the past.")
        return date


class EnquiryForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = ContactEnquiry
        fields = ["name", "email", "phone", "message"]
        widgets = {"message": forms.Textarea(attrs={"rows": 4})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._style()

    def clean_phone(self):
        return normalise_mobile(self.cleaned_data["phone"])
