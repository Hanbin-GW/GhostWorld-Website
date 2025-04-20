from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *
from allauth.socialaccount.models import SocialAccount
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
import requests

from allauth.socialaccount.providers.oauth2.views import (
    OAuth2Adapter,
    OAuth2CallbackView,
    OAuth2LoginView,
)
# Create your views here.

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def plugin(request):
    return render(request, 'Plugins.html')

def rule(request):
    return render(request, 'Rule.html')

def custom_item(request):
    return render(request, 'CustomItem.html')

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


def open_ticket(request):
    if not request.user.is_authenticated:
        return redirect('account_login')

    # 디스코드 연동 여부 확인
    if not SocialAccount.objects.filter(user=request.user, provider='discord').exists():
        return HttpResponseForbidden("디스코드 유저만 티켓을 열 수 있어요.")

    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.user = request.user
            ticket.save()
            return redirect('ticket_success')  # 티켓 제출 후 이동할 페이지
    else:
        form = TicketForm()

    return render(request, 'ticket_form.html', {'form': form})

@login_required
def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    # 권한 체크: 본인이거나 staff(admin)만 접근 가능
    if request.user != ticket.user and not request.user.is_staff:
        return HttpResponseForbidden("권한이 없습니다.")

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.sender = request.user
            msg.ticket = ticket
            msg.save()
            return redirect('ticket_detail', ticket_id=ticket.id)
    else:
        form = MessageForm()

    return render(request, 'ticket_detail.html', {
        'ticket': ticket,
        'form': form,
        'messages': ticket.messages.all().order_by('created_at')
    })