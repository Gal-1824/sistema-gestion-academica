from django.http import Http404
from django.shortcuts import render, redirect
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Facultades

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


def dashboard(request):
    return render(request, 'dashboard.html', {'secciones': SECCIONES, 'reportes': REPORTES})


def lista(request, seccion):
    if seccion not in SECCIONES:
        raise Http404
    return render(request, 'lista.html', {'seccion': seccion, 'titulo': SECCIONES[seccion]})


def formulario(request, seccion, pk=None):
    if seccion not in SECCIONES:
        raise Http404
    if request.method == 'POST':
        return redirect('lista', seccion=seccion)
    return render(request, 'formulario.html',
                  {'seccion': seccion, 'titulo': SECCIONES[seccion], 'editando': bool(pk)})


def reporte(request, nombre):
    if nombre not in REPORTES:
        raise Http404
    return render(request, 'reporte.html', {'titulo': REPORTES[nombre]})


def facultades_lista(request):
    facultades = Facultades.objects.all().order_by('id_facultad')

    return render(request, 'facultades/lista.html', {
        'facultades': facultades
    })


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

    return render(request, 'facultades/formulario.html', {
        'editando': False
    })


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


def facultades_desactivar(request, pk):
    facultad = get_object_or_404(Facultades, pk=pk)

    if request.method == 'POST':
        facultad.estado = 'inactivo'
        facultad.save(update_fields=['estado'])
        messages.success(request, 'Facultad desactivada correctamente.')

    return redirect('facultades_lista')
