from django.contrib import admin
from django.utils.html import format_html
from .models import *
from .models import Ticket, Message

# Register your models here.

admin.site.site_header = "Ghost World Admin"
admin.site.site_title = "Ghost World Admin Portal"
admin.site.index_title = "Welcome to Ghost World Admin"

class TicketAdmin(admin.ModelAdmin):
    list_display = ("id", "subject", "user", "created_at", "chat_link")
    readonly_fields = ("subject", "message")

    def chat_link(self, obj):
        url = f"/ticket/{obj.id}/"
        return format_html('<a class="button" href="{}">채팅창 열기</a>', url)

admin.site.register(CustomItem)

admin.site.register(CustomRole)

admin.site.register(Attendance)

admin.site.register(Perks)

admin.site.register(Ticket, TicketAdmin)

admin.site.register(Message)