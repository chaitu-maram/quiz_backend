from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display  = ('name', 'class_name', 'school', 'id_no', 'phone_no', 'age', 'created_at')
    exclude       = ('password',)   # never show password hash in admin
    search_fields = ('name', 'school', 'id_no', 'phone_no')
    list_filter   = ('class_name', 'school')
    ordering      = ('-created_at',)