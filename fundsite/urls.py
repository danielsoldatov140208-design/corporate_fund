from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.views.i18n import set_language
from portal import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.projects, name='projects'),
    path('courses/', views.courses, name='courses'),
    path('course_detail<int:pk>/', views.course_detail, name='course_detail'),
    path('forums/', views.forums, name='forums'),
    path('forums/<int:pk>/', views.forum_detail, name='forum_detail'),
    path('events/', views.events, name='events'),
    path('event_detail/<int:pk>/', views.event_detail, name='event_detail'),
    path('contests/', views.contests, name='contests'),
    path('partners/', views.partners, name='partners'),
    path('trustees/', views.trustees, name='trustees'),
    path('activity/', views.activity, name='activity'),
    path('documents/', views.documents, name='documents'),
    path('documents/<int:pk>/', views.document_view, name='document_view'),
    path('news/', views.news, name='news'),
    path('news/<int:pk>/', views.news_detail, name='news_detail'),
    path('contact/', views.contact, name='contact'),
    path('health/', views.health, name='health'),
    path('project/<int:pk>/', views.project_detail, name='project'),
    path('set-language/', set_language, name='set_language'),
    path('attachments/<str:attachment>/<int:pk>/preview/<int:page_number>/', views.attachment_preview, name='attachments_preview')
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
