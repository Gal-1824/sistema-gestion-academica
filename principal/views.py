from django import forms
from django.contrib import messages
from django.core.paginator import Paginator
from django.db import IntegrityError, models
from django.db.models import Q
from django.forms import modelform_factory
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.contrib.auth.hashers import make_password
from django.contrib.auth.hashers import check_password
from .models import Usuarios
from functools import wraps

from .models import (Asignaturas, Calificaciones, Carreras, Docentes, Estudiantes,
                     Facultades, Matriculas, PeriodosAcademicos, PlanEstudio, Secciones)

SECCIONES = {
    'facultades': 'Facultades',
    'carreras': 'Carreras',
    'asignaturas': 'Asignaturas',
    'plan-estudio': 'Plan de estudio',
    'estudiantes': 'Estudiantes',
    'docentes': 'Docentes',
    'periodos': 'Períodos académicos',
    'secciones': 'Secciones',
    'matriculas': 'Matrícula',
    'calificaciones': 'Calificaciones',
}

REPORTES = {
    'historial': 'Historial académico del estudiante',
    'matriculados': 'Matriculados por sección',
    'rendimiento': 'Rendimiento por período',
}

MODELOS = {
    'facultades': Facultades, 'carreras': Carreras, 'asignaturas': Asignaturas,
    'plan-estudio': PlanEstudio, 'estudiantes': Estudiantes, 'docentes': Docentes,
    'periodos': PeriodosAcademicos, 'secciones': Secciones,
    'matriculas': Matriculas, 'calificaciones': Calificaciones,
}

# Campos que se llenan solos y no se muestran en el formulario
OCULTOS = ['fecha_matricula', 'fecha_registro']

# Valor de "estado" al dar de baja (por defecto 'inactivo')
ESTADO_BAJA = {'matriculas': 'retirada', 'periodos': 'cerrado'}


def requiere_login(vista):
    @wraps(vista)
    def verificar_sesion(request, *args, **kwargs):
        if not request.session.get('usuario_id'):
            return redirect('login')

        return vista(request, *args, **kwargs)

    return verificar_sesion

def _404():
    raise Http404


def _form_class(modelo):
    def campo(f, **kwargs):
        if isinstance(f, models.DateField) and not isinstance(f, models.DateTimeField):
            kwargs['widget'] = forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')
        return f.formfield(**kwargs)

    excluir = [f.name for f in modelo._meta.fields if f.name in OCULTOS]
    return modelform_factory(modelo, exclude=excluir, formfield_callback=campo)

@requiere_login
def dashboard(request):
    return render(request, 'dashboard.html', {'secciones': SECCIONES, 'reportes': REPORTES})

@requiere_login
def lista(request, seccion):
    modelo = MODELOS.get(seccion) or _404()
    campos = modelo._meta.fields[1:7]  # primeras columnas del modelo

    qs = modelo.objects.all().order_by('pk')
    relaciones = [f.name for f in campos if f.is_relation]
    if relaciones:
        qs = qs.select_related(*relaciones)

    q = request.GET.get('q', '').strip()
    if q:
        condicion = Q()
        for f in campos:
            if isinstance(f, (models.CharField, models.TextField)):
                condicion |= Q(**{f'{f.name}__icontains': q})
        qs = qs.filter(condicion)

    page = Paginator(qs, 15).get_page(request.GET.get('page'))

    filas = []
    for obj in page:
        celdas = []
        for f in campos:
            valor = getattr(obj, f'get_{f.name}_display')() if f.choices else getattr(obj, f.name)
            celdas.append('—' if valor in (None, '') else valor)
        filas.append({'pk': obj.pk, 'celdas': celdas})

    return render(request, 'lista.html', {
        'seccion': seccion,
        'titulo': SECCIONES[seccion],
        'q': q,
        'page': page,
        'columnas': [f.verbose_name.capitalize() for f in campos],
        'filas': filas,
    })

@requiere_login
def formulario(request, seccion, pk=None):
    modelo = MODELOS.get(seccion) or _404()
    obj = get_object_or_404(modelo, pk=pk) if pk else None
    form = _form_class(modelo)(request.POST or None, instance=obj)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Registro guardado correctamente.')
        return redirect('lista', seccion=seccion)

    return render(request, 'formulario.html', {
        'seccion': seccion,
        'titulo': SECCIONES[seccion],
        'form': form,
        'editando': bool(pk),
    })

@requiere_login
@require_POST
def baja(request, seccion, pk):
    modelo = MODELOS.get(seccion) or _404()
    obj = get_object_or_404(modelo, pk=pk)
    try:
        if hasattr(obj, 'estado'):
            obj.estado = ESTADO_BAJA.get(seccion, 'inactivo')
            obj.save(update_fields=['estado'])
        else:
            obj.delete()
        messages.success(request, 'Operación realizada correctamente.')
    except IntegrityError:
        messages.error(request, 'No se puede eliminar: tiene datos relacionados.')
    return redirect('lista', seccion=seccion)

@requiere_login
def reporte(request, nombre):
    if nombre not in REPORTES:
        raise Http404
    return render(request, 'reporte.html', {'titulo': REPORTES[nombre]})

@requiere_login
def facultades_lista(request):
    facultades = Facultades.objects.all().order_by('id_facultad')
    return render(request, 'facultades/lista.html', {'facultades': facultades})

@requiere_login
def facultades_crear(request):
    if request.method == 'POST':
        codigo = request.POST.get('codigo', '').strip()
        nombre = request.POST.get('nombre', '').strip()
        decano = request.POST.get('decano', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()

        if not codigo or not nombre:
            messages.error(request, 'El código y el nombre son obligatorios.')
            return redirect('facultades_crear')

        if Facultades.objects.filter(codigo__iexact=codigo).exists():
            messages.error(request, 'Ya existe una facultad con ese código.')
            return redirect('facultades_crear')

        if Facultades.objects.filter(nombre__iexact=nombre).exists():
            messages.error(request, 'Ya existe una facultad con ese nombre.')
            return redirect('facultades_crear')

        Facultades.objects.create(
            codigo=codigo,
            nombre=nombre,
            decano=decano or None,
            descripcion=descripcion or None,
            estado='activo'
        )
        messages.success(request, 'Facultad registrada correctamente.')
        return redirect('facultades_lista')

    return render(request, 'facultades/formulario.html', {'editando': False})

@requiere_login
def facultades_editar(request, pk):
    facultad = get_object_or_404(Facultades, pk=pk)

    if request.method == 'POST':
        codigo = request.POST.get('codigo', '').strip()
        nombre = request.POST.get('nombre', '').strip()
        decano = request.POST.get('decano', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()

        if not codigo or not nombre:
            messages.error(request, 'El código y el nombre son obligatorios.')
            return redirect('facultades_editar', pk=pk)

        if Facultades.objects.filter(codigo__iexact=codigo).exclude(pk=pk).exists():
            messages.error(request, 'Ese código ya pertenece a otra facultad.')
            return redirect('facultades_editar', pk=pk)

        if Facultades.objects.filter(nombre__iexact=nombre).exclude(pk=pk).exists():
            messages.error(request, 'Ese nombre ya pertenece a otra facultad.')
            return redirect('facultades_editar', pk=pk)

        facultad.codigo = codigo
        facultad.nombre = nombre
        facultad.decano = decano or None
        facultad.descripcion = descripcion or None
        facultad.save()

        messages.success(request, 'Facultad actualizada correctamente.')
        return redirect('facultades_lista')

    return render(request, 'facultades/formulario.html', {
        'facultad': facultad,
        'editando': True
    })

@requiere_login
def facultades_desactivar(request, pk):
    facultad = get_object_or_404(Facultades, pk=pk)

    if request.method == 'POST':
        facultad.estado = 'inactivo'
        facultad.save(update_fields=['estado'])
        messages.success(request, 'Facultad desactivada correctamente.')

    return redirect('facultades_lista')


def iniciar_sesion(request):
    if request.session.get('usuario_id'):
        return redirect('dashboard')

    if request.method == 'POST':
        nombre_usuario = request.POST.get('nombre_usuario', '').strip()
        contrasena = request.POST.get('contrasena', '')

        try:
            usuario = Usuarios.objects.get(
                nombre_usuario=nombre_usuario
            )

            if usuario.activo and check_password(
                contrasena,
                usuario.contrasena
            ):
                request.session.cycle_key()

                request.session['usuario_id'] = usuario.id_usuario
                request.session['nombre_usuario'] = usuario.nombre_usuario
                request.session['rol'] = usuario.rol

                return redirect('dashboard')

        except Usuarios.DoesNotExist:
            pass

        messages.error(
            request,
            'Usuario o contraseña incorrectos.'
        )

    return render(request, 'login.html')


@require_POST
def cerrar_sesion(request):
    request.session.flush()
    return redirect('login')
