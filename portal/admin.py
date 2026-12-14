from django.contrib import admin
from portal.models import News,Document,Partner,Project,Event,SiteSettings,Trustee,ProjectFile,EventFile,NewsFile
from django.conf import settings
from portal.services import generate_pdf_preview,replace_pdf_preview


class NewsFileInline(admin.TabularInline):
    model = NewsFile

class NewsAdmin(admin.ModelAdmin):
    list_display = ("id","title","created_at","is_published")
    search_fields = ("title","content","short_description")
    list_filter = ("is_published","created_at")
    ordering = ("is_published",)
    list_display_links = ("title","created_at","is_published")
    inlines = [NewsFileInline]

admin.site.register(News,NewsAdmin)


class DocumentAdmin(admin.ModelAdmin):
    list_display = ("id","title","created_at","is_published")
    search_fields = ("title","description")
    list_filter = ("is_published","created_at","language")
    list_display_links = ("title","created_at","is_published")

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)

        if obj.file.name.lower().endswith(".pdf") and "file" in form.changed_data:
            output_dir = settings.PREVIEW_ROOT / str(obj.id)
            replace_pdf_preview(obj.file.path, output_dir)

admin.site.register(Document,DocumentAdmin)


class PartnerAdmin(admin.ModelAdmin):
    list_display = ("id","name","created_at","is_published")
    search_fields = ("name","description")
    list_filter = ("is_published","created_at")
    list_display_links = ("name","created_at","is_published")
    
admin.site.register(Partner,PartnerAdmin)


class ProjectFileInline(admin.TabularInline):
    model = ProjectFile


class ProjectAdmin(admin.ModelAdmin):
    list_display = ("id","title","created_at","is_published","status")
    search_fields = ("title","short_description")
    list_filter = ("is_published","created_at","status")
    list_display_links = ("title","created_at","is_published")
    inlines = [ProjectFileInline]

admin.site.register(Project,ProjectAdmin)


class EventFileInline(admin.TabularInline):
    model = EventFile


class EventAdmin(admin.ModelAdmin):
    list_display = ("id","title","created_at","is_published","location","event_date")
    search_fields = ("title","content","location")
    list_filter = ("is_published","created_at","event_date")
    list_display_links = ("title","created_at","is_published")
    inlines = [EventFileInline]

admin.site.register(Event,EventAdmin)


class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists() and super().has_add_permission(request)
        
    def has_delete_permission(self, request, obj=None):
        return False

admin.site.register(SiteSettings,SiteSettingsAdmin)


class TrusteeAdmin(admin.ModelAdmin):
    list_display = ("name","job_title","priority","is_published")
    search_fields = ("name","job_title")
    list_filter = ("priority","is_published")
    list_display_links = ("name","job_title","priority","is_published")

admin.site.register(Trustee,TrusteeAdmin)


