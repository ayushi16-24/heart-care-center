from django.contrib import admin

from .models import Appointment, ContactEnquiry, Department, Doctor, Facility


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("name", "description")


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("name", "qualifications", "specialization", "experience", "is_active")
    list_editable = ("is_active",)
    list_filter = ("is_active", "department")
    search_fields = ("name", "qualifications", "specialization")


@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ("name", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("name",)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("patient_name", "mobile", "department", "doctor", "preferred_date", "status", "created_at")
    list_editable = ("status",)
    list_filter = ("status", "department", "doctor", "preferred_date")
    search_fields = ("patient_name", "mobile", "email")
    date_hierarchy = "preferred_date"


@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "created_at")
    list_filter = ("created_at",)
    search_fields = ("name", "email", "phone", "message")
    readonly_fields = ("name", "email", "phone", "message", "created_at")


from .models import GalleryImage, SiteStat  # noqa: E402


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("__str__", "category", "order", "is_active")
    list_editable = ("order", "is_active")
    list_filter = ("category", "is_active")
    search_fields = ("caption",)


@admin.register(SiteStat)
class SiteStatAdmin(admin.ModelAdmin):
    list_display = ("label", "value", "order", "is_active")
    list_editable = ("value", "order", "is_active")
    search_fields = ("label",)
