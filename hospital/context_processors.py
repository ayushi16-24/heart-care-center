from django.conf import settings


def hospital_info(request):
    # Anchor links point to the homepage sections from any page.
    return {
        "nav_prefix": "" if request.path == "/" else "/",
        "hospital": {
            "name": settings.HOSPITAL_NAME,
            "address": settings.HOSPITAL_ADDRESS,
            "phones": settings.HOSPITAL_PHONES,
            "whatsapp": settings.HOSPITAL_WHATSAPP,
        },
    }
