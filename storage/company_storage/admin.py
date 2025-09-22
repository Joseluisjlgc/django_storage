from django.contrib import admin

# Register your models here.

from .models import *

myModels = [Company, Entity, User, File]

admin.site.register(myModels)