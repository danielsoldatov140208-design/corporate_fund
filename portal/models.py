from  django.db import models
from portal.storage import private_storage


class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False) 
    short_description = models.CharField(max_length=300)
    image = models.ImageField(upload_to="news/", blank=True)

    def __str__(self):
        return self.title


class Document(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    file = models.FileField(upload_to="documents/", storage=private_storage)
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title


class Partner(models.Model):
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to="partners/", blank=True)
    description = models.TextField()
    website = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=200)
    short_description  = models.CharField(max_length=300)
    content = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20,choices=[
        ("planned","Запланирован"),
        ("in_progress","В процессе",),
        ("completed","Завершён")],
        default="planned")
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class Event(models.Model):
    title = models.CharField(max_length=200)
    short_description  = models.CharField(max_length=300)
    content = models.TextField()
    image = models.ImageField(upload_to="events/", blank=True)
    location = models.CharField(max_length=200)
    event_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class SiteSettings(models.Model):
    id = models.PositiveIntegerField(primary_key=True, default=1, editable=False)
    phone = models.CharField(max_length=30)
    email = models.EmailField()
    address = models.CharField(max_length=300)
    working_hours = models.CharField(max_length=200,blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(id=1),
                name="site_settings_singleton"
            )
        ]


class Trustee(models.Model):
    name = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="photos_trustees/", blank=True)
    is_published = models.BooleanField(default=False)
    priority = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.name

class BaseFile(models.Model):
    title = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True

    def __str__(self):
        return self.title

    
class ProjectFile(BaseFile):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="files")
    file = models.FileField(upload_to="project_files/", storage=private_storage)


class EventFile(BaseFile):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="files")
    file = models.FileField(upload_to="event_files/", storage=private_storage)


class NewsFile(BaseFile):
    news = models.ForeignKey(News,  on_delete=models.CASCADE, related_name="files")
    file = models.FileField(upload_to="news_files/", storage=private_storage)

