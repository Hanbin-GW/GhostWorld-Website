"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('about/', views.about,name='about'),
    path('accounts/', include('allauth.urls')),
    path('', views.index),
    path('plugin/', views.plugin, name='plugin'),
    path('rule/', views.rule, name='rule'),
    path('ruleEn/', views.ruleEn, name='ruleEn'),
    path('attendance/', views.employee_attendance, name='attendance'),
    path('intro/', views.intro, name='intro'),
    path('create_ticket/', views.create_ticket, name='create_ticket'),
    path('ticket/<int:ticket_id>/', views.ticket_conversation, name='ticket_conversation'),
    path('support/ticket/<int:ticket_id>/', views.admin_ticket_conversation, name='admin_ticket_conversation'),
    path('custom_item/', views.custom_item, name='custom_item'),
    path('plugin/classic/', views.classic, name='classic'),
]
