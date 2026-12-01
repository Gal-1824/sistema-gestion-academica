# Sistema de gestión académica

Esta aplicación web está diseñada para administrar los procesos académicos de una universidad, desde el ingreso de un estudiante hasta el registro de sus calificaciones finales. Agrupa en una sola plataforma la gestión de carreras, planes de estudio, asignaturas, docentes y estudiantes, así como la planificación de los períodos académicos, la apertura de secciones, la matrícula y el control de notas por período.

## Alcance del sistema

El diseño contempla que cada usuario acceda según su rol. El personal administrativo gestiona el catálogo de carreras, asignaturas y secciones, y supervisa el proceso de matrícula. Los docentes consultan sus secciones asignadas, la lista de estudiantes matriculados y registran las calificaciones. Los estudiantes se matriculan en las asignaturas disponibles, consultan su historial académico y revisan sus notas, su índice académico y su avance dentro del plan de estudios.

El proyecto contempla un panel administrativo y reportes para consultar el historial de un estudiante, los matriculados por sección y el rendimiento por período.

## Problema que aborda

- **Datos duplicados e inconsistentes.** Un mismo estudiante puede figurar con datos distintos en el registro de su universidad o en las listas de los docentes.
- **Matrícula lenta y propensa a errores.** Se presentan matrículas duplicadas, secciones que superan su cupo, estudiantes inscritos en asignaturas sin haber aprobado los requisitos y secciones sin docente asignado.
- **Calificaciones difíciles de registrar y consultar.** Las actas de notas en papel o en hojas de cálculo se pierden, se alteran o se entregan con retraso, y no existe un historial confiable por período.
- **Cálculo manual del índice académico y del avance de carrera.** Esto puede provocar errores en la certificación del rendimiento del estudiante y en la verificación de requisitos de graduación.
- **Falta de reportes confiables para la toma de decisiones.** Como el rendimiento por asignatura, la tasa de aprobación por período o la demanda de cupos en cada sección.
- **Poca trazabilidad y seguridad.** Cualquier persona con acceso al archivo puede modificar datos sensibles sin dejar registro de quién lo hizo.

## Objetivo general

Desarrollar una aplicación web que permita gestionar de forma segura y ordenada la información académica de una universidad: estudiantes, docentes, carreras, asignaturas, períodos, matrícula y calificaciones.

## Tecnologías utilizadas y previstas

| Capa | Tecnología |
| --- | --- |
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python + Django |
| Base de datos | Supabase + PostgreSQL |
| Control de versiones | Git + GitHub |
| Despliegue | Render |

## Estado actual del proyecto

El equipo reporta que ya implementó la base de datos en Supabase con PostgreSQL y datos de prueba. El archivo SQL incluido reproduce el esquema de 11 tablas sin registros. La carpeta del proyecto incluye la estructura inicial y las reglas de Git para excluir archivos sensibles y temporales. La aplicación Django, su conexión a Supabase y el despliegue en Render corresponden a etapas posteriores.

## Integrantes

| Nombre | Cuenta universitaria |
| --- | --- |
| Jorge Daniel Vasquez Maradiaga | 2023110124 |
| Gahel Gamaliel Gallo Garay | 2023110137 |
| Jorge Daniel Munguia Amador | 2023120238 |
| Miguel Angel Figueroa Pineda | 2022110011 |

## Instrucciones para ejecutar el proyecto

### Etapa actual

1. Cloná el repositorio con `git clone https://github.com/Gal-1824/sistema-gestion-academica.git` y entrá en la carpeta con `cd sistema-gestion-academica`.
2. Si ya tenés la base de la Actividad 3.1, abrí el editor SQL de ese proyecto en Supabase. Para crear una copia en una base vacía, ejecutá primero `database/esquema.sql` una sola vez.
3. Ejecutá `database/verificar.sql`. El resultado esperado es una lista con los nombres de las 11 tablas.

### Próxima etapa con Django

Cuando estén disponibles `manage.py`, `requirements.txt` y `.env.example`, abrí PowerShell en la carpeta que contiene esos archivos y ejecutá:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Completá en `.env` la clave de Django y las variables de conexión a la base de desarrollo. Después ejecutá:

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Abrí http://127.0.0.1:8000/ en tu navegador.
