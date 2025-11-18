from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static   # 이거 추가!

from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('about/', views.about, name='about'),
    path('accounts/', include('allauth.urls')),
    path('', views.index),
    path('plugin/', views.plugin, name='plugin'),
    path('rule/', views.rule, name='rule'),
    path('ruleEn/', views.ruleEn, name='ruleEn'),
    path('dev', views.devp, name='dev'),
    path('attendance/', views.employee_attendance, name='attendance'),
    path('intro/', views.intro, name='intro'),
    path('create_ticket/', views.create_ticket, name='create_ticket'),
    path('ticket/<int:ticket_id>/', views.ticket_conversation, name='ticket_conversation'),
    path('close_ticket/<int:ticket_id>/', views.close_ticket, name='close_ticket'),
    path('get_messages/<int:ticket_id>/', views.get_messages, name='get_messages'),
    path('custom_item/', views.custom_item, name='custom_item'),
    path('custom_role/', views.custom_role, name='custom_role'),
    path('contact/', views.contact, name='contact'),
    path('plugin/classic/', views.classic, name='classic'),
    path('cdc/',views.cdc, name='cdc'),
    path('cdc/debugging', views.debugging, name='debugging'),
    path('cdc/family/', views.family, name='family'),
    path('cdc/csap/', views.csap, name='csap'),
    path('cdc/World/', views.world, name='world'),
    path('cdc/3D/', views.D3Models, name='3d'),
    path('cdc/Web/', views.WebDevelopment, name='web'),
    path('cdc/Major/', views.major, name='major'),
    path('accounts/profile/', views.profile, name='profile'),
    path('cdc/Expert/', views.ericsson, name='ericsson'),
    path('cdc/NontraditionalLearner/', views.NontraditionalLearner, name='nontraditionallearner'),
    path('cdc/EV/', views.evidence, name='evidence'),
    path('cdc/ContextualReview/', views.contextual, name='contextual'),
    path("pf/", views.portfolio, name="portfolio"),
    path("demo/", views.demo, name="demo"),
    path("progressive/", views.progressive, name="progressive"),
    # mincraft path
    path('minecraft/', view=views.minecraft, name='minecraft'),
    path("api/summarize/", view=views.summarize_page, name="summarize_page"),
]

# 👉 이걸 맨 마지막에 추가해줘야 해!!
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
