from django.urls import path
from . import views

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    path('', views.home, name='home'),
    path('join/', views.join, name='join'),
    path('volunteers/', views.volunteers, name='volunteers'),
    path('about/', views.about, name='about'),
    path('gallery/', views.gallery, name='gallery'),
    path("education/",views.education,name="education"),
    path("contact/",views.contact,name="contact"),
    path("donation/",views.donation,name="donation"),
    path("news/",views.news,name="news"),
]


# media files serve

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)