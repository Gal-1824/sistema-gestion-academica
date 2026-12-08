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

## Arquitectura general del sistema

La aplicación utiliza una arquitectura cliente-servidor. El usuario interactúa con el sistema desde un navegador web mediante las plantillas HTML y los estilos CSS. Django procesa las solicitudes y ejecuta la lógica de la aplicación, mientras que Supabase proporciona la base de datos PostgreSQL donde se almacena la información.

El flujo general de comunicación es el siguiente:

    Usuario
       |
       v
    Navegador web
       |
       v
    Frontend (HTML / CSS)
       |
       v
    Backend (Python + Django)
       |
       v
    Supabase (PostgreSQL)

## Estado actual del proyecto

El equipo implementó la base de datos en Supabase con PostgreSQL y un esquema de 11 tablas. La aplicación Django ya se encuentra configurada y conectada correctamente a esta base de datos.

Actualmente, el proyecto cuenta con:

- Proyecto Django configurado y ejecutándose localmente.
- Conexión funcional entre Django y Supabase.
- Modelos Django generados a partir de las tablas existentes.
- Panel principal del administrador.
- Navegación entre los módulos contemplados en el sistema.
- CRUD de Facultades con operaciones de creación, consulta, edición y desactivación lógica de registros.
- Plantillas HTML y estilos CSS iniciales.

El resto de los módulos y reportes forman parte del alcance previsto para el desarrollo. El despliegue en Render se encuentra pendiente.

## Base de datos

La base de datos utiliza PostgreSQL y está alojada en Supabase. El esquema contempla las siguientes 11 tablas:

- usuarios
- facultades
- carreras
- asignaturas
- plan_estudio
- estudiantes
- docentes
- periodos_academicos
- secciones
- matriculas
- calificaciones

Django se conecta a la base de datos mediante la variable de entorno `DATABASE_URL`, definida en el archivo `.env`.

Los modelos generados a partir de las tablas existentes utilizan `managed=False`. Esto permite que Django consulte y manipule los registros sin administrar la estructura de esas tablas mediante migraciones.

**Importante:** no se debe ejecutar `python manage.py migrate` para crear o modificar las tablas existentes de Supabase. La estructura de la base de datos se administra directamente en Supabase.

## Integrantes

| Nombre | Cuenta universitaria |
| --- | --- |
| Jorge Daniel Vasquez Maradiaga | 2023110124 |
| Gahel Gamaliel Gallo Garay | 2023110137 |
| Jorge Daniel Munguia Amador | 2023120238 |
| Miguel Angel Figueroa Pineda | 2022110011 |

## Instrucciones para ejecutar el proyecto

### 1. Clonar el repositorio

Cloná el repositorio con el siguiente comando y entrá en la carpeta del proyecto:

```bash
git clone https://github.com/Gal-1824/sistema-gestion-academica.git
cd sistema-gestion-academica
```

### 2. Crear y activar el entorno virtual

En Windows, abrí PowerShell en la carpeta del proyecto y ejecutá:

```powershell
py -m venv venv
venv\Scripts\activate
```

### 3. Instalar las dependencias

```powershell
pip install -r requirements.txt
```

### 4. Configurar las variables de entorno

Creá un archivo `.env` en la carpeta principal del proyecto, tomando como referencia `.env.example`.

Configurá las siguientes variables con los valores correspondientes:

```env
SECRET_KEY=tu_clave_secreta
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_URL=postgresql://usuario:contrasena@host:5432/postgres
```

Los datos de conexión deben obtenerse desde la configuración del proyecto correspondiente en Supabase. No compartas ni subas el archivo `.env` al repositorio, ya que contiene información sensible.

### 5. Ejecutar el servidor de desarrollo

```powershell
python manage.py runserver
```

Abrí http://127.0.0.1:8000/ en tu navegador.

**Nota:** las tablas utilizadas por la aplicación ya existen en Supabase y los modelos están configurados con `managed=False`. Por esta razón, no es necesario ejecutar `python manage.py migrate` para crear esas tablas.

## Repositorio de GitHub

El código fuente del proyecto se encuentra disponible en:

https://github.com/Gal-1824/sistema-gestion-academica

## Aplicación publicada

**Plataforma prevista:** Render.

**Estado:** pendiente de despliegue.

**URL de la aplicación:** se agregará cuando el despliegue se haya completado y verificado correctamente.