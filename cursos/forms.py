from django import forms
from .models import Instructor, Curso

# Forms para Instructor y Curso
# Estos formularios se pueden usar para crear y editar instancias de Instructor 
# y Curso en las vistas.
class InstructorForm(forms.ModelForm):
    class Meta:
        model = Instructor
        fields = '__all__'

class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = '__all__'