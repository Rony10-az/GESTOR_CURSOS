from django.db import models


class Instructor(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} - {self.especialidad}"

class Curso(models.Model):
    nombre = models.CharField(max_length=100)
    duracion = models.IntegerField()
    nivel = models.CharField(max_length=50)

    # Relación con Instructor, un curso tiene un instructor y un instructor puede tener varios cursos

    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} - {self.nivel} - {self.duracion} horas - Instructor: {self.instructor.nombre}"
