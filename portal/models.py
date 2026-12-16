from  django.db import models
from portal.storage import private_storage


class News(models.Model):
    title = models.CharField(verbose_name="Название", max_length=200)
    content = models.TextField(verbose_name="Содержание")
    created_at = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)
    short_description = models.CharField(verbose_name="Краткое описание", max_length=300)
    image = models.ImageField(verbose_name="Изображение", upload_to="news/", blank=True)
    is_published = models.BooleanField(verbose_name="Опубликовано", default=False)
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"


class Document(models.Model):
    title = models.CharField(verbose_name="Название", max_length=200)
    description = models.TextField(verbose_name="Описание")
    file = models.FileField(verbose_name="Файл", upload_to="documents/", storage=private_storage)
    language = models.CharField(verbose_name="Язык", max_length=2, default="ru" ,choices=[
        ("ru","русский"),
        ("kk","казахский"),
        ("en","английский")
    ])
    created_at = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)
    is_published = models.BooleanField(verbose_name="Опубликовано", default=False)
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Документ"
        verbose_name_plural = "Документы"


class Partner(models.Model):
    name = models.CharField(verbose_name="Название", max_length=200)
    logo = models.ImageField(verbose_name="Логотип", upload_to="partners/")
    description = models.TextField(verbose_name="Описание")
    website = models.URLField(verbose_name="Сайт", blank=True)
    created_at = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)
    is_published = models.BooleanField(verbose_name="Опубликовано", default=False)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Партнёр"
        verbose_name_plural = "Партнёры"


class Project(models.Model):
    title = models.CharField(verbose_name="Название", max_length=200)
    short_description  = models.CharField(verbose_name="Краткое описание", max_length=300)
    content = models.TextField(verbose_name="Содержание")
    image = models.ImageField(verbose_name="Изображение", upload_to="projects/", blank=True)
    created_at = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)
    status = models.CharField(verbose_name="Статус", max_length=20,choices=[
        ("planned","Запланирован"),
        ("in_progress","В процессе",),
        ("completed","Завершён")],
        default="planned")
    is_published = models.BooleanField(verbose_name="Опубликовано", default=False)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"


class Event(models.Model):
    title = models.CharField(verbose_name="Название", max_length=200)
    short_description  = models.CharField(verbose_name="Краткое описание", max_length=300)
    content = models.TextField(verbose_name="Содержание")
    image = models.ImageField(verbose_name="Изображение", upload_to="events/", blank=True)
    location = models.CharField(verbose_name="Место проведения", max_length=200)
    event_date = models.DateField(verbose_name="Дата мероприятия")
    created_at = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)
    is_published = models.BooleanField(verbose_name="Опубликовано", default=False)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Мероприятие"
        verbose_name_plural = "Мероприятия"


class Course(models.Model):
    title = models.CharField(verbose_name="Название", max_length=200)
    short_description  = models.CharField(verbose_name="Краткое описание", max_length=300)
    content = models.TextField(verbose_name="Содержание")
    image = models.ImageField(verbose_name="Изображение", upload_to="courses/", blank=True)
    created_at = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)
    is_published = models.BooleanField(verbose_name="Опубликовано", default=False)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"


class Forum(models.Model):
    title = models.CharField(verbose_name="Название", max_length=200)
    short_description  = models.CharField(verbose_name="Краткое описание", max_length=300)
    content = models.TextField(verbose_name="Содержание")
    image = models.ImageField(verbose_name="Изображение", upload_to="forums/", blank=True)
    location = models.CharField(verbose_name="Место проведения", max_length=200)
    forum_date = models.DateField(verbose_name="Дата проведения форума")
    created_at = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)
    is_published = models.BooleanField(verbose_name="Опубликовано", default=False)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Форум"
        verbose_name_plural = "Форумы"


class Trustee(models.Model):
    name = models.CharField(verbose_name="Имя", max_length=100)
    job_title = models.CharField(verbose_name="Должность", max_length=100)
    image = models.ImageField(verbose_name="Фотография", upload_to="photos_trustees/")
    is_published = models.BooleanField(verbose_name="Опубликовано", default=False)
    priority = models.PositiveIntegerField(verbose_name="Приоритет", default=1)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Попечитель"
        verbose_name_plural = "Попечители"


class SiteSettings(models.Model):
    id = models.PositiveIntegerField(verbose_name="Идентификатор", primary_key=True, default=1, editable=False)
    phone = models.CharField(verbose_name="Телефон", max_length=30)
    email = models.EmailField(verbose_name="Электронная почта")
    address = models.CharField(verbose_name="Адрес", max_length=300)
    working_hours = models.CharField(verbose_name="Часы работы", max_length=200,blank=True)
    updated_at = models.DateTimeField(verbose_name="Дата обновления", auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(id=1),
                name="site_settings_singleton"
            )
        ]
        verbose_name = "Настройки сайта"
        verbose_name_plural = "Настройки сайта"


class BaseFile(models.Model):
    title = models.CharField(verbose_name="Название", max_length=200)
    created_at = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)

    class Meta:
        abstract = True

    def __str__(self):
        return self.title

    
class ProjectFile(BaseFile):
    project = models.ForeignKey(Project, verbose_name="Проект", on_delete=models.CASCADE, related_name="files")
    file = models.FileField(verbose_name="Файл", upload_to="project_files/", storage=private_storage)

    class Meta:
        verbose_name = "Файл проекта"
        verbose_name_plural = "Файлы проекта"


class EventFile(BaseFile):
    event = models.ForeignKey(Event, verbose_name="Мероприятие", on_delete=models.CASCADE, related_name="files")
    file = models.FileField(verbose_name="Файл", upload_to="event_files/", storage=private_storage)

    class Meta:
        verbose_name = "Файл мероприятия"
        verbose_name_plural = "Файлы мероприятия"


class NewsFile(BaseFile):
    news = models.ForeignKey(News,  verbose_name="Новость", on_delete=models.CASCADE, related_name="files")
    file = models.FileField(verbose_name="Файл", upload_to="news_files/", storage=private_storage)

    class Meta:
        verbose_name = "Файл новости"
        verbose_name_plural = "Файлы новостей"


class CourseFile(BaseFile):
    course = models.ForeignKey(Course, verbose_name="Курсы", on_delete=models.CASCADE, related_name="files")
    file = models.FileField(verbose_name="Файл", upload_to="course_files/", storage=private_storage)

    class Meta:
        verbose_name = "Файл курса"
        verbose_name_plural = "Файлы курсов"


class ForumFile(BaseFile):
    forum = models.ForeignKey(Forum, verbose_name="Форумы", on_delete=models.CASCADE, related_name="files")
    file = models.FileField(verbose_name="Файл", upload_to="forum_files/", storage=private_storage)

    class Meta:
        verbose_name = "Файл форума"
        verbose_name_plural = "Файлы форумов"
