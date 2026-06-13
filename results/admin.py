from django.contrib import admin
from .models import Student, Subject, Mark, Result

admin.site.register(Student)
admin.site.register(Subject)
admin.site.register(Mark)
admin.site.register(Result)
