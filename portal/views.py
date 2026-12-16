from django.shortcuts import get_object_or_404, render
from django.http import JsonResponse
from portal.models import News,Document,Partner,Project,Event,Trustee
from django.conf import settings
from django.http import Http404, FileResponse
from portal import services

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


def courses(request):
    return page(request, 'courses')


def forums(request):
    events = Event.objects.filter(is_published=True).order_by("-event_date")
    return page(request, 'forums',{"events":events})


def events(request):
    events = Event.objects.filter(is_published=True).order_by("-event_date")
    return page(request, 'forums', {"events": events})


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk, is_published=True)
    return render(request, 'event_detail.html', {
        'event': event,
        'page_slug': 'event-detail',
    })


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


def documents(request):
    documents = Document.objects.filter(is_published=True).order_by("-created_at")
    for doc in documents:
        folder_path = settings.PREVIEW_ROOT / "documents" / str(doc.id)
        doc.page_count = services.count_pages(folder_path)
    return page(request, 'documents',{"documents":documents})


def news(request):
    articles = News.objects.filter(is_published=True).order_by("-created_at")
    return page(request, 'news',{"articles":articles})


def news_detail(request, pk):
    article = get_object_or_404(News, pk=pk, is_published=True)
    return render(request, 'news_detail.html', {
        'article': article,
        'page_slug': 'news-detail',
    })


def contact(request):
    return page(request, 'contact')


def health(request):
    return JsonResponse({"status":"ok"})


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk, is_published=True)
    return render(request, 'project_detail.html', {
        'project': project,
        'page_slug': 'project_detail',
    })

def document_preview(request, pk, page_number):
    get_object_or_404(Document, pk=pk, is_published=True)
    path = settings.PREVIEW_ROOT / "documents" / str(pk) / f"page{page_number}.png"
    if not path.is_file():
        raise Http404("Страница не найдена")
    response = FileResponse(open(path, "rb"), content_type="image/png")
    response["Content-Disposition"] = "inline"
    response["X-Content-Type-Options"] = "nosniff"
    return response


def document_view(request, pk):
    document = get_object_or_404(Document, pk=pk, is_published=True)
    page_count = services.count_pages(settings.PREVIEW_ROOT / "documents" / str(document.id))
    if not page_count:
        raise Http404("Предпросмотр документа недоступен")
    return render(request, "document_view.html", {
        "document": document,
        "page_count": page_count,
        "page_range": range(1, page_count + 1),
    })
