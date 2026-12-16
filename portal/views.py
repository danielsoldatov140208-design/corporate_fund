from django.shortcuts import get_object_or_404, render
from django.http import JsonResponse
from portal.models import News,Document,Partner,Project,Event,Trustee,Forum,Course,NewsFile,ProjectFile,EventFile,ForumFile,CourseFile
from django.conf import settings
from django.http import Http404, FileResponse
from portal.services import prepare_attachments,count_pages


PAGES = {
    'about': 'О фонде',
    'projects': 'Проекты',
    'courses': 'Курсы',
    'forums': 'Форумы и события',
    'contests': 'Конкурсы',
    'partners': 'Сотрудничество',
    'trustees': 'Попечительский совет',
    'activity': 'Деятельность',
    'documents': 'Документы',
    'news': 'Новости',
    'contact': 'Контакты',
}


def home(request):
    latest_news = News.objects.filter(is_published=True).order_by('-created_at')[:4]
    partner_logos = Partner.objects.filter(is_published=True).exclude(logo='').order_by('name')
    return render(request, 'home.html', {
        'page_slug': 'home',
        'latest_news': latest_news,
        'partner_logos': partner_logos,
    })


def page(request, slug, extra_context=None):
    context = {
            'slug': slug,
            'page_name': PAGES[slug],
            'page_slug': slug,
            'page_number': str(list(PAGES).index(slug) + 1).zfill(2),
            }
    if extra_context:
        context.update(extra_context)
    return render(request,'page.html', context)


def about(request):
    return page(request, 'about')


def projects(request):
    projects = Project.objects.filter(is_published=True)
    return page(request, 'projects',{"projects":projects})


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk, is_published=True)
    project_files = prepare_attachments(project.files.all(), "project_files")
    return render(request, 'project_detail.html', {'project': project,'page_slug': 'project_detail','project_files': project_files})


def courses(request):
    courses = Course.objects.filter(is_published=True).order_by("-created_at")
    return page(request, 'courses', {'courses': courses})


def course_detail(request,  pk):
    course = get_object_or_404(Course, pk=pk, is_published=True)
    course_files = prepare_attachments(course.files.all(), "course_files")
    return render (request, 'course_detail.html', {'course': course, 'page_slug': 'course_detail', 'course_files': course_files,})


def forums(request):
    forums = Forum.objects.filter(is_published=True).order_by("-forum_date")
    return page(request, 'forums',{"forums":forums})


def forum_detail(request, pk):
    forum = get_object_or_404(Forum, pk=pk, is_published=True)
    forum_files = prepare_attachments(forum.files.all(), "forum_files")
    return render(request, 'forum_detail.html', {'forum': forum, 'page_slug': 'forum_detail', 'forum_files': forum_files,})


def events(request):
    events = Event.objects.filter(is_published=True).order_by("-event_date")
    return page(request, 'events', {"events": events})


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk, is_published=True)
    event_files = prepare_attachments(event.files.all(), "event_files")
    return render(request, 'event_detail.html', {'event': event,'page_slug': 'event-detail','event_files': event_files})


def contests(request):
    return page(request, 'contests')


def partners(request):
    partners = Partner.objects.filter(is_published=True).order_by("-created_at")
    return page(request, 'partners', {"partners": partners})


def trustees(request):
    trustees = Trustee.objects.filter(is_published=True).order_by("priority","id")
    return page(request, 'trustees', {"trustees":trustees})


def activity(request):
    return page(request, 'activity')



def news(request):
    articles = News.objects.filter(is_published=True).order_by("-created_at")
    return page(request, 'news',{"articles":articles})


def news_detail(request, pk):
    article = get_object_or_404(News, pk=pk, is_published=True)
    article_files = prepare_attachments(article.files.all(), "news_files")
    return render(request, 'news_detail.html', {'article': article,'page_slug': 'news-detail', 'article_files': article_files,})



def contact(request):
    return page(request, 'contact')


def health(request):
    return JsonResponse({"status":"ok"})


def documents(request):
    documents = Document.objects.filter(is_published=True).order_by("-created_at")
    prepare_attachments(documents, "documents")
    return page(request, 'documents',{"documents":documents})


def attachment_preview(request, attachment, pk, page_number):
    attachment_dict = {"news": (NewsFile, "news_files", "news__is_published"),
                       "document": (Document, "documents", "is_published"),
                       "forum": (ForumFile, "forum_files", "forum__is_published"),
                       "course": (CourseFile, "course_files", "course__is_published"),
                       "event": (EventFile, "event_files", "event__is_published"),
                       "project": (ProjectFile, "project_files", "project__is_published")
                       }
    if not attachment in attachment_dict:
        raise Http404("Страница не найдена")
    model, folder, field = attachment_dict[attachment]
    get_object_or_404(model, pk=pk, **{field: True})
    path = settings.PREVIEW_ROOT / folder / str(pk) / f"page{page_number}.png"
    if not path.is_file():
        raise Http404("Страница не найдена")
    response = FileResponse(open(path, "rb"), content_type="image/png")
    response["Content-Disposition"] = "inline"
    response["X-Content-Type-Options"] = "nosniff"
    return response


def document_view(request, pk):
    document = get_object_or_404(Document, pk=pk, is_published=True)
    page_count = count_pages(settings.PREVIEW_ROOT / "documents" / str(document.id))
    if not page_count:
        raise Http404("Предпросмотр документа недоступен")
    return render(request, "document_view.html", {
        "document": document,
        "page_count": page_count,
        "page_range": range(1, page_count + 1),
    })
