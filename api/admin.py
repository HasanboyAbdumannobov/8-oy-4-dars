from django.contrib import admin

from .models import Brand, Automobile


admin.site.register([Brand, Automobile])