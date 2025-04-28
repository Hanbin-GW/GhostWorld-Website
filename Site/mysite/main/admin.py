from django.contrib import admin
from .models import *
from .models import Ticket, Message

# Register your models here.

admin.site.site_header = "Ghost World Admin"
admin.site.site_title = "Ghost World Admin Portal"
admin.site.index_title = "Welcome to Ghost World Admin"

admin.site.register(CustomItem)

admin.site.register(CustomRole)

admin.site.register(Attendance)

admin.site.register(Ticket)

admin.site.register(Message)