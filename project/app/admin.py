from django.contrib import admin

# Register your models here.
from .models import aadhar,Student
# from .models import *

admin.site.register(aadhar)
admin.site.register(Student)