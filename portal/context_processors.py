from portal.models import SiteSettings

def global_site_settings(request):
    settings = SiteSettings.objects.first()
    return {"settings":settings}
