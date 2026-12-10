from django.core.management.base import BaseCommand

from hospital.models import Department, Doctor, Facility

DEPARTMENTS = [
    ("Cardiology", "fa-solid fa-heart-pulse", "Heart care, angiography, angioplasty and ECHO."),
    ("Obstetrics & Gynecology", "fa-solid fa-person-pregnant", "Women's health, obstetric and gynecological care."),
    ("Orthopedics", "fa-solid fa-bone", "Joint replacement and arthroscopy."),
    ("Physiotherapy", "fa-solid fa-person-walking", "Manual physiotherapy and rehabilitation."),
    ("Clinical Dietetics & Nutrition", "fa-solid fa-apple-whole", "Diet planning and nutrition guidance."),
    ("Diabetes & Thyroid Care", "fa-solid fa-droplet", "Diabetes and thyroid management."),
    ("General Medical Consultation", "fa-solid fa-user-doctor", "General medical consultations."),
]

FACILITIES = [
    ("24×7 Emergency Facility", "fa-solid fa-truck-medical"),
    ("Angiography", "fa-solid fa-heart-pulse"),
    ("Angioplasty", "fa-solid fa-heart-circle-check"),
    ("ECG", "fa-solid fa-wave-square"),
    ("ECHO", "fa-solid fa-stethoscope"),
    ("T.M.T.", "fa-solid fa-person-running"),
    ("CT", "fa-solid fa-circle-dot"),
    ("All Blood Investigations", "fa-solid fa-vials"),
    ("Color Doppler", "fa-solid fa-circle-nodes"),
    ("Digital X-Ray", "fa-solid fa-x-ray"),
    ("Endoscopy", "fa-solid fa-microscope"),
]

# Data taken from the hospital brief and official center flyer.
DOCTORS = [
    dict(
        name="Dr. Rajesh Kumar Pandey",
        qualifications="MBBS, MD (Medicine), DM (Cardiology) – SMS Medical College, Jaipur",
        designation="HOD Cardiology Dept., Metro Mas Hospital, Jaipur",
        specialization="Cardiology & Interventional Heart Care",
        experience="22+ Years",
        department="Cardiology",
        photo="doctors/dr-rajesh-kumar-pandey.jpg",
        introduction=(
            "HOD Cardiology Dept., Metro Mas Hospital, Jaipur. "
            "Ex. HOD Cardiology Dept., Balaji Hospital, Jaipur · "
            "Ex. HOD Cardiology Dept., Chirayu Hospital, Jaipur · "
            "Ex. Associate Professor, Mahatma Gandhi Hospital, Jaipur · "
            "Ex. Consultant Cardiologist, Fortis Hospital, Jaipur."
        ),
    ),
    dict(
        name="Dr. Nirmala Yaduvanshi",
        qualifications="MBBS, MS (Obstetrician & Gynecologist)",
        designation="Infertility Specialist & Laparoscopic Surgeon",
        specialization="Obstetrics & Gynecology, Infertility, Laparoscopic Surgery",
        experience="17+ Years",
        department="Obstetrics & Gynecology",
        photo="doctors/dr-nirmala-yaduvanshi.jpg",
    ),
    dict(
        name="DTN. Prachi Pandey",
        qualifications="Clinical Dietician & Nutrition",
        designation="Chairman · Clinical Dietician & Nutrition",
        specialization="Clinical Dietetics & Nutrition",
        department="Clinical Dietetics & Nutrition",
        photo="doctors/dtn-prachi-pandey.jpg",
        introduction="Chairman at Heart Care Center – Multispeciality Hospital Trust, specializing in Clinical Dietetics & Nutrition.",
    ),
    dict(
        name="Dr. Parth Sarthi Pandey",
        qualifications="MBBS – NIMS Medical College, Jaipur",
        designation="Physician",
        specialization="General Medical Consultation",
        department="General Medical Consultation",
        photo="doctors/dr-parth-sarthi-pandey.jpg",
    ),
    dict(
        name="Dr. Avinash Saini (PT)",
        qualifications="Physiotherapy (PT)",
        designation="Senior Physiotherapist · Manual Physiotherapist",
        specialization="Manual Physiotherapy & Rehabilitation",
        department="Physiotherapy",
        photo="doctors/dr-avinash-saini.jpg",
    ),
    dict(
        name="Dr. Kashish Bansal",
        qualifications="MBBS, DNB (Orthopedics)",
        designation="Orthopedic Surgeon",
        specialization="Joint Replacement & Arthroscopy",
        department="Orthopedics",
        photo="doctors/dr-kashish-bansal.jpg",
    ),
]


class Command(BaseCommand):
    help = "Load departments, facilities and doctors from the hospital brief and flyer (safe to re-run)."

    def handle(self, *args, **options):
        depts = {}
        for order, (name, icon, desc) in enumerate(DEPARTMENTS):
            obj, _ = Department.objects.update_or_create(name=name, defaults={"icon": icon, "description": desc, "order": order})
            depts[name] = obj

        for order, (name, icon) in enumerate(FACILITIES):
            Facility.objects.update_or_create(name=name, defaults={"icon": icon, "order": order})

        for order, item in enumerate(DOCTORS):
            d = dict(item)
            dept = depts.get(d.pop("department"))
            Doctor.objects.update_or_create(name=d.pop("name"), defaults={**d, "department": dept, "order": order})

        self.stdout.write(self.style.SUCCESS("Hospital data loaded."))
