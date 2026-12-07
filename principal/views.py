from django.http import Http404
from django.shortcuts import render, redirect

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