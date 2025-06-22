from django import forms
from .models import *

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['user', 'status']

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['subject', 'message']
        widgets = {
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '제목을 입력하세요'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '내용을 입력하세요'}),
        }
        labels = {
            'subject': '문의 제목',
            'message': '문의 내용',
        }

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3, 'placeholder': '메시지를 입력하세요...'}),
        }
        labels = {
            'text': '메시지 내용',
        }
