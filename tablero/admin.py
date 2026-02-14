from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from .models import Usuario

admin.site.register(Usuario)
