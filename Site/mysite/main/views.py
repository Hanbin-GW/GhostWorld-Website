from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *
from allauth.socialaccount.models import SocialAccount
from django.http import HttpResponseForbidden
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.http import JsonResponse, HttpResponseBadRequest
from django.http import HttpResponse
import json, re, textwrap, os
import requests
from openai import OpenAI
import mysite.settings

client = OpenAI(
    api_key=mysite.settings.OPENAI_API_KEY,
)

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
    perks = Perks.objects.all()
    return render(request, 'Plugins/Classic.html', {'perks': perks})

def intro(request):
    return render(request, 'intro.html')

def devp(request):
    return render(request, 'Rule_dev.html')
def cdc(request):
    return render(request, 'Portfolio.html')
def debugging(request):
    return render(request, 'portpolio/Debugging.html')
def family(request):
    return render(request, 'portpolio/Family.html')
def csap(request):
    return render(request, 'portpolio/CSAP.html')
def contact(request):
    return render(request, 'contact.html')
def world(request):
    return render(request, 'portpolio/World.html')
def D3Models(request):
    return render(request, 'portpolio/D3.html')
def WebDevelopment(request):
    return render(request, 'portpolio/WebDevelopment.html')
def NontraditionalLearner(request):
    return render(request, 'portpolio/NontraditionalLearner.html')
def major(request):
    return render(request, 'portpolio/Major.html')

def ericsson(request):
    return render(request, 'portpolio/ERICSSON.html')

def evidence(request):
    return render(request, 'portpolio/Evidence.html')

def contextual(request):
    return render(request, 'portpolio/ContextualReview.html')

def portfolio(request):
    return render(request, 'pf.html')

def demo(request):
    return render(request, 'demo.html')

def progressive(request):
    return render(request, 'PROGRESSIVE.html')

def get_discord_avatar_url(user_id, avatar_hash):
    if not avatar_hash:
        return "https://cdn.discordapp.com/embed/avatars/0.png"
    return f"https://cdn.discordapp.com/avatars/{user_id}/{avatar_hash}.png"

def profile(request):
    try:
        social_account = SocialAccount.objects.get(user=request.user, provider='discord')
        extra_data = social_account.extra_data
    except SocialAccount.DoesNotExist:
        extra_data = {}

    context = {
        'discord_username': extra_data.get('username'),
        'discord_tag': f"{extra_data.get('username')}#{extra_data.get('discriminator')}" if extra_data else None,
        'discord_email': extra_data.get('email'),
        'discord_locale': extra_data.get('locale'),
        'discord_avatar_url': get_discord_avatar_url(extra_data.get('id'), extra_data.get('avatar')),
    }
    return render(request, 'accounts/profile.html', context)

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

def _strip_html(html: str, max_chars: int = 8_000) -> str:
    text = re.sub(r"<[^>]+>", " ", html)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:max_chars]

@csrf_exempt
@require_POST
def summarize_page(request):
    try:
        body       = json.loads(request.body)
        raw_html   = body["html"]
        want_lang  = body.get("lang", "ko")          # 기본: 한국어
    except (KeyError, json.JSONDecodeError):
        return HttpResponseBadRequest("json { html } required")

    clean_text = _strip_html(raw_html)

    # OpenAI 호출 (Chat Completions)  :contentReference[oaicite:0]{index=0}
    rsp = client.chat.completions.create(
        model="gpt-4o-mini",      # 빠르고 저렴
        messages=[
            {"role": "system",
             "content": f"You are a helpful English summarization assistant."
                        f"When the user requests, summarize the text concisely in English,"
                        f"within about 200 characters focusing only on the key points."},
            {"role": "user",
             "content": f"Please summarize the following page:\n\n{clean_text}"}
        ],
        max_tokens=200,
        temperature=0.3,
    )

    summary = rsp.choices[0].message.content.strip()
    return JsonResponse({"summary": summary})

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