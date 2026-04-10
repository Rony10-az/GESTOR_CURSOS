from django.contrib import admin
from .models import Instructor, Curso

class InstructorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'especialidad')

class CursoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'duracion', 'nivel', 'instructor')
    list_filter = ('nivel', 'instructor')

admin.site.register(Instructor, InstructorAdmin)
admin.site.register(Curso, CursoAdmin)