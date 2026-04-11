

# DESCRIPCION DEL PROYECTO

Este proyecto consiste en el desarrollo de una aplicación web utilizando Django, cuyo objetivo es gestionar cursos e instructores.

El sistema permite realizar operaciones CRUD (Crear, Leer, Actualizar y Eliminar) tanto para los cursos como para los instructores, además de establecer una relación entre ambas entidades, donde cada curso está asignado a un instructor.


## 🛠️ Tecnologías utilizadas

- Python 3
- Django
- HTML5
- Bootstrap (opcional para estilos)
- SQLite (base de datos por defecto)
- Git y GitHub

## Pasos de instalacion y ejecucion

1. Verificación del entorno de desarrollo

Se valida la disponibilidad de las herramientas necesarias en el sistema:

![Verificacion](docs/VERIFICACION.png)

2. Inicialización del repositorio

Se crea el directorio del proyecto y se inicializa el control de versiones:

![INICIO DEL PROYECTO](docs/CREACIONDELPROYECTO(1).png)

3. Configuración de archivos base

   README.md → Documentación técnica del proyecto

   .gitignore → Exclusión de archivos no versionables (entorno virtual, caché, etc.)

![REAMDE Y GITIGNORE](docs/README%20Y%20GITIGNORE.png)

4. Creacion del entorno virtual y instalacion de django 

![ENTORNO VIRTUAL](docs/EntornoVirtual.png)

5. Estructuración del proyecto Django

    django-admin startproject config 

    python manage.py startapp cursos

![BASEPROYECTO](docs/BASEPROYECTO.png)

6. Inicializacion del proyecto 
   
   python manage.py runserver

## 🖼️ Capturas de pantalla de la app funcionando

### 📌 Lista de cursos
![Lista de cursos](docs/ListaCurso.png)

### 📌 Registro de curso
![Registro de curso](docs/FormularioCurso.png)

### 📌 Lista de instructores
![Lista de instructores](docs/ListaIntructores.png)

### 📌 Formulario de instructor
![Formulario instructor](docs/FormularioIns.png)


# AUTOR

## RONY JHOSTIN QUINTANA LLANQUE