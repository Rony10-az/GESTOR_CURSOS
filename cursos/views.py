from django.shortcuts import render ,redirect,get_object_or_404
from .models import Instructor, Curso
from .forms import InstructorForm, CursoForm



def lista_instructores(request):
    instructores = Instructor.objects.all()
    return render(request, 'cursos/instructores_lista.html', {'instructores': instructores})

def crear_instructor(request):
    form = InstructorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_instructores')
    return render(request, 'cursos/instructores_form.html', {'form': form})

def editar_instructor(request, id):
    obj = get_object_or_404(Instructor, id=id)
    form = InstructorForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect('lista_instructores')
    return render(request, 'cursos/instructores_form.html', {'form': form})

def eliminar_instructor(request, id):
    get_object_or_404(Instructor, id=id).delete()
    return redirect('lista_instructores')


def lista_cursos(request):
    cursos = Curso.objects.select_related('instructor').all()
    return render(request, 'cursos/cursos_lista.html', {'cursos': cursos})

def crear_curso(request):
    form = CursoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_cursos')
    return render(request, 'cursos/cursos_form.html', {'form': form})
def editar_curso(request, id):
    obj = get_object_or_404(Curso, id=id)
    form = CursoForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect('lista_cursos')
    return render(request, 'cursos/cursos_form.html', {'form': form})
def eliminar_curso(request, id):
    get_object_or_404(Curso, id=id).delete()
    return redirect('lista_cursos')
# Create your views here.
