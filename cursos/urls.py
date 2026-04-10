from django.urls import path
from . import views

urlpatterns = [
    path('instructores/', views.lista_instructores, name='lista_instructores'),
    path('instructores/crear/', views.crear_instructor, name='crear_instructor'),
    path('cursos/', views.lista_cursos, name='lista_cursos'),
    path('cursos/crear/', views.crear_curso, name='crear_curso'),
    path('instructores/editar/<int:id>/', views.editar_instructor, name='editar_instructor'),
    path('instructores/eliminar/<int:id>/', views.eliminar_instructor, name='eliminar_instructor'),
    path('cursos/editar/<int:id>/', views.editar_curso, name='editar_curso'),
    path('cursos/eliminar/<int:id>/', views.eliminar_curso, name='eliminar_curso'),
]