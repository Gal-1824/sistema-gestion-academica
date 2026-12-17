# Sistema de Gestión Académica

Aplicación web desarrollada para gestionar y organizar los procesos académicos de una institución universitaria, centralizando la información de estudiantes, docentes, asignaturas, matrículas, calificaciones y períodos académicos.

El proyecto busca facilitar la administración académica mediante una plataforma que permite consultar información, gestionar registros y generar reportes para apoyar el seguimiento del rendimiento estudiantil.

---

## Tabla de contenidos

- [Descripción del proyecto](#descripción-del-proyecto)
- [Funcionalidades principales](#funcionalidades-principales)
- [Módulos del sistema](#módulos-del-sistema)
- [Reportes académicos](#reportes-académicos)
- [Tecnologías utilizadas](#tecnologías-utilizadas)
- [Requisitos previos](#requisitos-previos)
- [Instalación y configuración](#instalación-y-configuración)
- [Base de datos](#base-de-datos)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Despliegue en Render](#despliegue-en-render)
- [Solución de problemas](#solución-de-problemas)
- [Integrantes del equipo](#integrantes-del-equipo)

---

## Descripción del proyecto

El Sistema de Gestión Académica reúne en una misma plataforma los registros necesarios para administrar la oferta académica de una universidad.

Permite conocer qué asignaturas cursa cada estudiante, cuántos cupos están disponibles en una sección y cómo se distribuyen los resultados académicos durante un período determinado.

El sistema cuenta con diferentes módulos que facilitan la administración de la información y la generación de reportes según los permisos del usuario.

## Funcionalidades principales

- Administración de facultades, carreras y asignaturas.
- Gestión de estudiantes y docentes.
- Organización de planes de estudio.
- Administración de períodos académicos.
- Gestión de secciones, horarios, aulas y cupos.
- Registro y consulta de matrículas.
- Registro de calificaciones y notas finales.
- Consulta del historial académico de los estudiantes.
- Generación de reportes de matrícula y rendimiento académico.
- Control de acceso a los reportes según el rol del usuario.

## Módulos del sistema

| Módulo | Funcionalidad |
|---|---|
| Catálogo académico | Organizar facultades, carreras, asignaturas y planes de estudio. |
| Personas | Consultar y administrar registros de estudiantes y docentes. |
| Planificación académica | Definir períodos académicos y secciones con docente, horario, aula y cupo. |
| Matrícula y calificaciones | Vincular estudiantes con secciones y registrar parciales, examen y nota final. |
| Reportes | Consultar historiales individuales, ocupación de secciones y rendimiento académico. |

## Reportes académicos

El sistema dispone de un apartado de reportes accesible desde el menú lateral después de iniciar sesión. Las opciones disponibles dependen del rol de la cuenta.

### 1. Historial del estudiante

Permite consultar el historial académico de un estudiante.

- El administrador puede realizar consultas mediante el número de cuenta.
- Cada estudiante puede consultar su propio historial.
- Presenta el índice registrado, las asignaturas y unidades valorativas aprobadas, el avance de carrera y las calificaciones por período.

### 2. Matrículas por sección

Disponible para administradores y docentes de la sección.

Permite seleccionar un período académico, filtrar por asignatura y elegir una sección para consultar:

- Docente asignado.
- Horario y cupos disponibles.
- Porcentaje de ocupación.
- Listado de estudiantes matriculados.

### 3. Rendimiento por período

Disponible para administradores y docentes, estos últimos únicamente para sus propias secciones.

Permite seleccionar un período académico y aplicar filtros por asignatura y carrera del estudiante.

Presenta un resumen general, promedios por asignatura y el detalle de los resultados académicos.

### Interpretación de indicadores

- **Ocupación:** se calcula dividiendo la cantidad de matrículas activas, aprobadas y reprobadas entre el cupo máximo. Los retiros quedan excluidos de ambos reportes grupales.
- **Rendimiento:** cada inscripción en una sección representa una matrícula. Por ejemplo, 24 estudiantes que cursan dos asignaturas representan 48 matrículas.
- **Aprobación:** se calcula dividiendo las matrículas aprobadas entre la suma de aprobadas y reprobadas. Las matrículas activas quedan pendientes.
- **Promedio general:** se obtiene promediando las notas finales registradas, incluyendo las calificaciones de cero. Las notas pendientes se excluyen y todas las notas tienen el mismo peso.

---

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Lenguaje de programación. |
| Django | Framework para el desarrollo web. |
| PostgreSQL | Sistema gestor de bases de datos. |
| Supabase | Servicio de alojamiento de PostgreSQL. |
| HTML | Estructura de las páginas web. |
| CSS | Diseño y presentación de la interfaz. |
| Git | Control de versiones. |
| GitHub | Almacenamiento y colaboración del código fuente. |
| Render | Despliegue y alojamiento de la aplicación. |

---

## Requisitos previos

Para ejecutar el proyecto localmente se necesita:

- Windows.
- Git instalado.
- Python 3.12 o 3.13.
- PowerShell.
- Acceso a la base de datos PostgreSQL del equipo.
- Una cuenta activa dentro de la aplicación.

---

## Instalación y configuración

### 1. Obtener el proyecto

Clonar el repositorio utilizando la rama de desarrollo:

```powershell
git clone --branch desarrollo https://github.com/Gal-1824/sistema-gestion-academica.git
cd sistema-gestion-academica
```

Si ya tienes el repositorio descargado, actualiza la rama de desarrollo:

```powershell
git switch desarrollo
git pull --ff-only origin desarrollo
```

### 2. Crear el entorno virtual

Desde la carpeta donde se encuentra el archivo `manage.py`, ejecutar:

```powershell
py -m venv .venv
```

Instalar las dependencias:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Crear el archivo `.env` a partir del ejemplo:

```powershell
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

### 3. Configurar las variables de entorno

Generar una clave secreta para Django:

```powershell
.\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Editar el archivo `.env`, ubicado junto a `manage.py`, y configurar los siguientes parámetros:

```dotenv
SECRET_KEY='reemplazar_por_la_clave_local'
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_URL=postgresql://usuario:contrasena@servidor:5432/postgres
```

Sustituir los valores de ejemplo por la clave generada y la cadena de conexión PostgreSQL proporcionada por el equipo.

**Importante:**
- Mantener el archivo `.env` fuera del repositorio Git.
- No compartir credenciales ni claves secretas.
- Si se utiliza la base de datos compartida, los cambios realizados localmente también serán visibles para los demás integrantes.

### 4. Verificar la configuración

Comprobar que el proyecto no presente errores de configuración:

```powershell
.\.venv\Scripts\python.exe manage.py check
```

Comprobar la disponibilidad de períodos académicos:

```powershell
.\.venv\Scripts\python.exe manage.py shell -c "from principal.models import PeriodosAcademicos; print('Periodos disponibles en la base', PeriodosAcademicos.objects.count())"
```

### 5. Ejecutar el servidor

Iniciar la aplicación:

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Abrir el navegador y acceder a:

```text
http://127.0.0.1:8000/
```

Iniciar sesión con una cuenta activa del sistema.

Para comprobar los reportes, utilizar una sección que tenga matrículas registradas y comparar los resultados mostrados con la información disponible en el sistema.

---

## Base de datos

El sistema utiliza PostgreSQL alojado en Supabase como motor de almacenamiento de información.

Django establece la conexión mediante la variable de entorno `DATABASE_URL` y utiliza los modelos definidos en `principal/models.py`.

### Estructura de la base de datos

Las 11 tablas académicas utilizan `managed = False`, por lo que su estructura se administra directamente en PostgreSQL y no mediante las migraciones de Django.

Los archivos relacionados con la base de datos son:

| Archivo | Descripción |
|---|---|
| `database/esquema.sql` | Contiene la definición de las tablas, claves y restricciones. Está destinado a una base de datos nueva. |
| `database/verificar.sql` | Permite comprobar la existencia de las tablas académicas sin modificar registros. |

**Consideraciones importantes:**

- No ejecutar `esquema.sql` sobre la base compartida que ya está configurada.
- Las migraciones de Django no crean las 11 tablas académicas.
- Una instalación independiente también necesita las tablas internas de Django, incluidas las utilizadas para las sesiones.
- Se requiere una cuenta activa de la aplicación para iniciar sesión.

---

## Estructura del proyecto

La aplicación utiliza Django para procesar las solicitudes, consultar PostgreSQL y devolver las páginas correspondientes al navegador.

Los principales archivos y directorios son:

| Archivo o carpeta | Responsabilidad |
|---|---|
| `config/settings.py` | Configuración general, variables de entorno, conexión y archivos estáticos. |
| `principal/urls.py` | Definición de rutas de acceso, gestión y reportes. |
| `principal/views.py` | Manejo de sesiones, panel, formularios e historial académico. |
| `principal/reportes.py` | Filtros, control de acceso por rol y cálculos de los reportes grupales. |
| `principal/templates/` | Plantillas HTML de las páginas y reportes. |
| `principal/static/css/estilos.css` | Estilos compartidos del panel y las consultas. |
| `database/` | Scripts SQL para la estructura y verificación de la base de datos. |
| `requirements.txt` | Dependencias necesarias para ejecutar el proyecto. |
| `build.sh` | Script de preparación para el despliegue. |
| `manage.py` | Punto de entrada para ejecutar los comandos administrativos de Django. |

---

## Despliegue en Render

La aplicación se encuentra preparada para desplegarse en Render utilizando el repositorio de GitHub.

El proyecto incluye el archivo `build.sh`, encargado de instalar las dependencias y recopilar los archivos estáticos necesarios para producción.

### Configuración del servicio

| Parámetro | Configuración |
|---|---|
| Build Command | `bash build.sh` |
| Start Command | `gunicorn config.wsgi:application` |
| Rama de despliegue | `desarrollo` |

### Variables de entorno

Configurar las siguientes variables desde el apartado **Environment** del servicio en Render:

| Variable | Configuración |
|---|---|
| `SECRET_KEY` | Clave secreta de Django para producción. |
| `DATABASE_URL` | Cadena de conexión a PostgreSQL en Supabase. |
| `DEBUG` | `False` |
| `ALLOWED_HOSTS` | Dominio del servicio de Render, sin protocolo ni rutas. |

Antes de publicar una actualización, verificar el estado del despliegue y la rama vinculada al servicio.

El equipo integra los cambios en la rama `desarrollo` y mantiene la rama `main` separada.

---

## Solución de problemas

| Problema | Posible solución |
|---|---|
| No aparecen períodos académicos. | Comprobar la conexión a la base de datos y verificar que existan registros disponibles. |
| No aparecen secciones. | Comprobar que la sección pertenezca al período y a la asignatura seleccionados. |
| El promedio muestra una raya. | Verificar que existan notas finales para las matrículas incluidas en el filtro. |
| No se puede iniciar sesión. | Comprobar que la cuenta esté registrada y activa. |
| Error de conexión a PostgreSQL. | Revisar `DATABASE_URL`, las credenciales y la disponibilidad del servidor de Supabase. |
| Error al ejecutar Django. | Verificar que el entorno virtual esté preparado y que las dependencias estén instaladas. |

---

## Integrantes del equipo

| Integrante | Cuenta universitaria |
|---|---|
| Jorge Daniel Vásquez Maradiaga | 2023110124 |
| Gahel Gamaliel Gallo Garay | 2023110137 |
| Jorge Daniel Munguía Amador | 2023120238 |
| Miguel Ángel Figueroa Pineda | 2022110011 |

---

**Proyecto académico – Sistema de Gestión Académica**

Desarrollado como parte de las actividades de formación universitaria.
