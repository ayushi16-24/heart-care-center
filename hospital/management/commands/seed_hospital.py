from django.core.management.base import BaseCommand

from hospital.models import Department, Doctor, Facility, GalleryImage

DEPARTMENTS = [
    ("Cardiology & Heart Care", "fa-solid fa-heart-pulse", "Dedicated cardiologist consultation, ECG, ECHO, and comprehensive heart disease management."),
    ("Free OPD, ECG & RBS", "fa-solid fa-hand-holding-medical", "Complimentary OPD consultation, ECG, and Random Blood Sugar (RBS) screening at Heart Care Center."),
    ("Interventional Cardiology", "fa-solid fa-heart-circle-check", "Angiography, coronary angioplasty (heart stenting), pacemaker, and cardiac emergency care."),
    ("Cardiac Diagnostics", "fa-solid fa-wave-square", "ECG, ECHO, TMT, Color Doppler, Digital X-Ray, and discounted lab tests with B Lal Path Lab."),
]

FACILITIES = [
    ("24×7 Emergency Facility", "fa-solid fa-truck-medical"),
    ("Free OPD Consultation", "fa-solid fa-user-doctor"),
    ("Free ECG", "fa-solid fa-wave-square"),
    ("Free RBS (Blood Sugar)", "fa-solid fa-droplet"),
    ("Angiography", "fa-solid fa-heart-pulse"),
    ("Angioplasty", "fa-solid fa-heart-circle-check"),
    ("ECHO", "fa-solid fa-stethoscope"),
    ("T.M.T.", "fa-solid fa-person-running"),
    ("CT", "fa-solid fa-circle-dot"),
    ("All Blood Investigations", "fa-solid fa-vials"),
    ("Color Doppler", "fa-solid fa-circle-nodes"),
    ("Digital X-Ray", "fa-solid fa-x-ray"),
]

# Dedicated Cardiology Center led by Dr. Rajesh Kumar Pandey.
DOCTORS = [
    dict(
        name="Dr. Rajesh Kumar Pandey",
        qualifications="MBBS, MD (Medicine), DM (Cardiology) – SMS Medical College, Jaipur",
        designation="HOD Cardiology Dept., Metro Mas Hospital, Jaipur",
        specialization="Cardiology & Interventional Heart Care",
        experience="22+ Years",
        department="Cardiology & Heart Care",
        photo="doctors/dr-rajesh-kumar-pandey.jpg",
        introduction=(
            "HOD Cardiology Dept., Metro Mas Hospital, Jaipur. "
            "Ex. HOD Cardiology Dept., Balaji Hospital, Jaipur · "
            "Ex. HOD Cardiology Dept., Chirayu Hospital, Jaipur · "
            "Ex. Associate Professor, Mahatma Gandhi Hospital, Jaipur · "
            "Ex. Consultant Cardiologist, Fortis Hospital, Jaipur."
        ),
    ),
]

GALLERY_IMAGES = [
    dict(
        image="gallery/hospital-building.jpg",
        category=GalleryImage.Category.INFRASTRUCTURE,
        caption="Heart Care Center – Hospital Building",
    ),
    dict(
        image="gallery/diagnostic-lab-area.jpg",
        category=GalleryImage.Category.DIAGNOSTICS,
        caption="Diagnostic Laboratory & Sample Collection Area",
    ),
    dict(
        image="gallery/medical-pharmacy-area.jpg",
        category=GalleryImage.Category.INFRASTRUCTURE,
        caption="Medical & Pharmacy Area",
    ),
    dict(
        image="gallery/echo-examination-room.jpg",
        category=GalleryImage.Category.DIAGNOSTICS,
        caption="ECHO, Ultrasound & Examination Room",
    ),
    dict(
        image="gallery/consultation-area.jpg",
        category=GalleryImage.Category.ENVIRONMENT,
        caption="Consultancy Area",
    ),
    dict(
        image="gallery/doctor-consultation-room.jpg",
        category=GalleryImage.Category.ENVIRONMENT,
        caption="Doctor Consultation Room",
    ),
]


class Command(BaseCommand):
    help = "Load cardiology departments, facilities, Dr. Rajesh Kumar Pandey and clinic gallery (safe to re-run)."

    def handle(self, *args, **options):
        dept_names = [name for name, _, _ in DEPARTMENTS]
        Department.objects.exclude(name__in=dept_names).delete()
        depts = {}
        for order, (name, icon, desc) in enumerate(DEPARTMENTS):
            obj, _ = Department.objects.update_or_create(
                name=name, defaults={"icon": icon, "description": desc, "order": order, "is_active": True}
            )
            depts[name] = obj

        facility_names = [name for name, _ in FACILITIES]
        Facility.objects.exclude(name__in=facility_names).delete()
        for order, (name, icon) in enumerate(FACILITIES):
            Facility.objects.update_or_create(name=name, defaults={"icon": icon, "order": order, "is_active": True})

        doctor_names = [d["name"] for d in DOCTORS]
        Doctor.objects.exclude(name__in=doctor_names).delete()
        for order, item in enumerate(DOCTORS):
            d = dict(item)
            dept = depts.get(d.pop("department"))
            Doctor.objects.update_or_create(
                name=d.pop("name"), defaults={**d, "department": dept, "order": order, "is_active": True}
            )

        gallery_paths = [g["image"] for g in GALLERY_IMAGES]
        GalleryImage.objects.exclude(image__in=gallery_paths).delete()
        for order, item in enumerate(GALLERY_IMAGES):
            g = dict(item)
            GalleryImage.objects.update_or_create(
                image=g.pop("image"), defaults={**g, "order": order, "is_active": True}
            )

        self.stdout.write(self.style.SUCCESS("Hospital data loaded."))
