from django.contrib import admin
from portal.models import News,Document,Partner,Project,Event,SiteSettings,Trustee,ProjectFile,EventFile,NewsFile,Forum,ForumFile,Course,CourseFile
from django.conf import settings
from portal.services import replace_pdf_preview
import shutil


class BaseAttachmentAdmin(admin.ModelAdmin):
    def save_formset(self, request, form, formset, change):
        deleted_ids = []
        for deleted_form in formset.deleted_forms:
            deleted_ids.append(deleted_form.instance.id)
        super().save_formset(request, form, formset, change)
    
        for obj in formset.new_objects:
            if obj.file.name.lower().endswith(".pdf"):
                output_dir = settings.PREVIEW_ROOT / self.preview_folder / str(obj.id)
                replace_pdf_preview(obj.file.path, output_dir)

        for item in formset.changed_objects:
            output_dir = settings.PREVIEW_ROOT / self.preview_folder / str(item[0].id)

            if "file" in item[1]:
                if item[0].file.name.lower().endswith(".pdf"):
                    replace_pdf_preview(item[0].file.path, output_dir)
                elif output_dir.exists():
                    shutil.rmtree(output_dir)

        for deleted in formset.deleted_objects:
            deleted.file.delete(save=False)
        for file_id in deleted_ids:
            output_dir = settings.PREVIEW_ROOT / self.preview_folder / str(file_id)
            if output_dir.exists():
                shutil.rmtree(output_dir) 


class ForumFileInline(admin.TabularInline):
    model = ForumFile


class ForumAdmin(BaseAttachmentAdmin):
    list_display = ("id", "title", "location", "created_at", "is_published")
    search_fields = ("title", "short_description", "content")
    list_filter = ("is_published", "created_at", "forum_date")
    list_display_links = ("id", "title", "location", "created_at", "is_published")
    inlines = [ForumFileInline]

    preview_folder = "forum_files"

admin.site.register(Forum,ForumAdmin)


class CourseFileInline(admin.TabularInline):
    model = CourseFile


class CourseAdmin(BaseAttachmentAdmin):
    list_display = ("id", "title", "created_at", "is_published")
    search_fields = ("title","short_description", "content")
    list_filter = ("is_published", "created_at")
    list_display_links = ("id", "title", "created_at", "is_published")
    inlines = [CourseFileInline]

    preview_folder = "corse_files"

admin.site.register(Course,CourseAdmin)


class NewsFileInline(admin.TabularInline):
    model = NewsFile

class NewsAdmin(BaseAttachmentAdmin):
    list_display = ("id","title","created_at","is_published")
    search_fields = ("title","content","short_description")
    list_filter = ("is_published","created_at")
    ordering = ("is_published",)
    list_display_links = ("title","created_at","is_published")
    inlines = [NewsFileInline]

    preview_folder = "news_files"

admin.site.register(News,NewsAdmin)


class DocumentAdmin(admin.ModelAdmin):
    list_display = ("id","title","created_at","is_published")
    search_fields = ("title","description")
    list_filter = ("is_published","created_at","language")
    list_display_links = ("title","created_at","is_published")

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)

        if obj.file.name.lower().endswith(".pdf") and "file" in form.changed_data:
            output_dir = settings.PREVIEW_ROOT / "documents_files" / str(obj.id)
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


class ProjectAdmin(BaseAttachmentAdmin):
    list_display = ("id","title","created_at","is_published","status")
    search_fields = ("title","short_description")
    list_filter = ("is_published","created_at","status")
    list_display_links = ("title","created_at","is_published")
    inlines = [ProjectFileInline]

    preview_folder = "project_files"

admin.site.register(Project,ProjectAdmin)


class EventFileInline(admin.TabularInline):
    model = EventFile


class EventAdmin(BaseAttachmentAdmin):
    list_display = ("id","title","created_at","is_published","location","event_date")
    search_fields = ("title","content","location")
    list_filter = ("is_published","created_at","event_date")
    list_display_links = ("title","created_at","is_published")
    inlines = [EventFileInline]

    preview_folder = "event_files"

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


