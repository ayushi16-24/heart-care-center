from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=60, default="fa-solid fa-stethoscope", help_text="Font Awesome classes")
    description = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class Doctor(models.Model):
    name = models.CharField(max_length=120)
    qualifications = models.CharField(max_length=200, blank=True)
    designation = models.CharField(max_length=200, blank=True)
    specialization = models.CharField(max_length=200, blank=True)
    experience = models.CharField(max_length=60, blank=True, help_text='e.g. "22+ Years"')
    introduction = models.TextField(blank=True)
    photo = models.ImageField(upload_to="doctors/", blank=True)
    department = models.ForeignKey(Department, null=True, blank=True, on_delete=models.SET_NULL, related_name="doctors")
    order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class Facility(models.Model):
    name = models.CharField(max_length=120)
    icon = models.CharField(max_length=60, default="fa-solid fa-circle-check", help_text="Font Awesome classes")
    order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "facilities"

    def __str__(self):
        return self.name


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    patient_name = models.CharField(max_length=120)
    mobile = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    department = models.ForeignKey(Department, null=True, blank=True, on_delete=models.SET_NULL)
    doctor = models.ForeignKey(Doctor, null=True, blank=True, on_delete=models.SET_NULL)
    preferred_date = models.DateField()
    preferred_time = models.CharField(max_length=20, blank=True)
    message = models.TextField(blank=True, verbose_name="Message / medical concern")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.patient_name} – {self.preferred_date} ({self.get_status_display()})"


class ContactEnquiry(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "contact enquiries"

    def __str__(self):
        return f"{self.name} ({self.created_at:%d %b %Y})"


class GalleryImage(models.Model):
    class Category(models.TextChoices):
        INFRASTRUCTURE = "infrastructure", "Hospital Infrastructure"
        DOCTORS = "doctors", "Doctors"
        MEDICAL_TEAM = "medical_team", "Medical Team"
        DIAGNOSTICS = "diagnostics", "Diagnostic Facilities"
        ENVIRONMENT = "environment", "Hospital Environment"

    category = models.CharField(max_length=30, choices=Category.choices)
    image = models.ImageField(upload_to="gallery/")
    caption = models.CharField(max_length=160, blank=True)
    order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "pk"]

    def __str__(self):
        return self.caption or f"{self.get_category_display()} #{self.pk}"


class SiteStat(models.Model):
    label = models.CharField(max_length=120)
    value = models.CharField(max_length=20, help_text="Enter only verified figures, e.g. 7 or 24×7")
    order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "pk"]
        verbose_name = "homepage statistic"
        verbose_name_plural = "homepage statistics"

    def __str__(self):
        return f"{self.label}: {self.value}"
