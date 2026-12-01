from portal.models import SiteSettings


def site_settings(request):
    settings = SiteSettings.objects.first()
    has_contact_details = bool(
        settings
        and any((settings.address, settings.email, settings.phone, settings.working_hours))
    )
    return {
        'site_settings': settings,
        'has_contact_details': has_contact_details,
    }
