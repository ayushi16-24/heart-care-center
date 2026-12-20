from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .content import DIAGNOSTICS_PARTNER, EXPERTISE, WHY_CHOOSE
from .forms import EnquiryForm
from .models import Department, Doctor, Facility, GalleryImage, SiteStat


def _gallery_context():
    gallery_qs = GalleryImage.objects.filter(is_active=True)
    active_categories = set(gallery_qs.values_list("category", flat=True))
    return {
        "gallery": gallery_qs,
        "gallery_categories": [
            (val, label) for val, label in GalleryImage.Category.choices if val in active_categories
        ],
    }


def _context(enquiry_form=None):
    return {
        "departments": Department.objects.filter(is_active=True),
        "doctors": Doctor.objects.filter(is_active=True),
        "facilities": Facility.objects.filter(is_active=True),
        "stats": [
            {"label": s.label, "value": s.value, "numeric": s.value.isdigit()}
            for s in SiteStat.objects.filter(is_active=True)
        ],
        "expertise": EXPERTISE,
        "diagnostics_partner": DIAGNOSTICS_PARTNER,
        "why_choose": WHY_CHOOSE,
        **_gallery_context(),
        "enquiry_form": enquiry_form if enquiry_form is not None else EnquiryForm(),
    }


def home(request):
    return render(request, "home.html", _context())


def gallery(request):
    return render(request, "gallery.html", _gallery_context())


@require_POST
def submit_enquiry(request):
    form = EnquiryForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Thanks for reaching out. Our team will get back to you soon.")
        return redirect("/#contact")
    messages.error(request, "Please correct the highlighted fields and try again.")
    return render(request, "home.html", _context(enquiry_form=form), status=400)


def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk, is_active=True)
    return render(request, "doctor_detail.html", {"doctor": doctor})


def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk, is_active=True)
    return render(request, "department_detail.html", {
        "department": department,
        "doctors": department.doctors.filter(is_active=True),
    })


def custom_404(request, exception=None):
    return render(request, "404.html", status=404)
