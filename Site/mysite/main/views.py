from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *
from allauth.socialaccount.models import SocialAccount
from django.http import HttpResponseForbidden
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from django.http import HttpResponse
import requests

def has_admin(user):
    return user.is_authenticated and user.groups.filter(name="ADMIN").exists()

def has_user(user):
    return user.is_authenticated and user.groups.filter(name="User").exists()

# @user_passes_test(has_admin)
# def ExampleEndpoint(request):
#     return render(request, 'index.html')

# {% if request.user.is_authenticated and request.user.groups|length %}
#     {% if request.user.groups.all.0.name == "ADMIN" %}
#         "내용"
#     {% endif %}
# {% endif %}

# from allauth.socialaccount.providers.oauth2.views import (
#     OAuth2Adapter,
#     OAuth2CallbackView,
#     OAuth2LoginView,
# )
# Create your views here.

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def plugin(request):
    return render(request, 'Plugins.html')

def rule(request):
    return render(request, 'Rule.html')

def ruleEn(request):
    return render(request, 'ghost_world_rules_en.html')

def custom_item(request):
    items = CustomItem.objects.all()
    return render(request, 'Plugins/CustomItem.html', {'items': items})

def custom_role(request):
    roles = CustomRole.objects.all()
    return render(request, 'Plugins/CustomRole.html', {'roles': roles})

def classic(request):
    return render(request, 'Plugins/Classic.html')

def intro(request):
    return render(request, 'intro.html')

def devp(request):
    return render(request, 'Rule_dev.html')
def cdc(request):
    return render(request, 'Portfolio.html')
def debugging(request):
    return render(request, 'portpolio/Debugging.html')
def employee_attendance(request):
    form = AttendanceForm(request.POST or None)
    attendance_records = Attendance.objects.all()  # Fetch all attendance records

    if request.method == 'POST' and form.is_valid():
        form.save()  # Save the form data (IN/OUT status)
        return redirect('employee_attendance')  # Reload the page after saving
    
    return render(request, 'attendance.html', {
        'form': form,
        'attendance_records': attendance_records  # Pass the records to the template
    })

@login_required
def create_ticket(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')  # 티켓 제목
        message = request.POST.get('message')  # 티켓 내용
        ticket = Ticket.objects.create(user=request.user, subject=subject, message=message)
        Message.objects.create(ticket=ticket, sender=request.user, text=message)

        webhook_url = 'https://discord.com/api/webhooks/1386681418121478194/boTZEUY2m7lOhz8oIGawPPlJ7i9thj-TQIXn-k22WGmkWBpH8w4xfYm9p_1ZrehXKaZI'
        data = {
            'content': f'<@&1106395725518082109>\n새 티켓이 생성되었습니다: {ticket.subject}\n (http://www.ghost-world.co.kr/admin/main/ticket/)',
            'username': 'Ghost World Ticket',
            'avatar_url': 'https://www.ghost-world.co.kr/static/images/Ghosts_insignia_CoDG.ico'
        }
        requests.post(webhook_url, json=data)
        
        return redirect('ticket_conversation', ticket_id=ticket.id)
    
    return render(request, 'tickets/create_ticket.html', {
        'form': TicketForm(),
    })
from .forms import MessageForm

@login_required
def ticket_conversation(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    messages = ticket.messages.all()

    if request.method == 'POST':
        form = MessageForm(request.POST)
        print("Form data:", request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.ticket = ticket
            message.sender = request.user
            message.save()
            return redirect('ticket_conversation', ticket_id=ticket_id)

    return render(request, 'tickets/ticket_conversation.html', {
        'ticket': ticket,
        'messages': messages,
        'form': MessageForm(),
        'user': request.user,
    })

@staff_member_required
def close_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    ticket.delete()
    return redirect('admin:main_ticket_changelist')

@login_required
def get_messages(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    messages = ticket.messages.all()

    messages_json = ""
    for message in messages:
        messages_json += f'{{"id": {message.id}, "sender": "{message.sender.username}", "text": "{message.text}", "created_at": "{message.created_at}"}}'
        if message != messages.last():
            messages_json += ", "

    return HttpResponse(f'[{messages_json}]', content_type='application/json')


# Minecraft 관련 뷰는 아직 구현되지 않았습니다.
def minecraft(request):
    return render(request, 'Minecraft/index.html')