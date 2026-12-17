"""Consultas de lectura para los reportes del panel."""
from django.db.models import Avg, Count, F, Max, Min, Q
from django.http import Http404
from django.shortcuts import render

from .models import Asignaturas, Carreras, Matriculas, PeriodosAcademicos, Secciones


def seleccion(opciones, valor):
    if not valor:
        return None
    for opcion in opciones:
        if str(opcion.pk) == valor:
            return opcion
    raise Http404("La selección no está disponible.")


def consultar(request, nombre, titulo):
    rol = request.session.get('rol')
    secciones = Secciones.objects.all()
    if rol == 'docente':
        secciones = secciones.filter(id_docente__id_usuario_id=request.session['usuario_id'])
    elif rol != 'administrador':
        raise Http404

    periodos = PeriodosAcademicos.objects.order_by('-anio', '-numero_periodo')
    if rol == 'docente':
        periodos = periodos.filter(pk__in=secciones.values('id_periodo'))
    periodo = seleccion(periodos, request.GET.get('periodo'))
    lista = nombre == 'matriculados'
    contexto = dict(titulo=titulo, lista=lista, periodos=periodos, periodo=periodo)
    if periodo:
        secciones = secciones.filter(id_periodo=periodo)
        materias = Asignaturas.objects.filter(
            pk__in=secciones.values('id_asignatura')
        ).order_by('nombre', 'codigo')
        materia = seleccion(materias, request.GET.get('asignatura'))
        contexto.update(materias=materias, materia=materia)
        if materia:
            secciones = secciones.filter(id_asignatura=materia)
        if lista:
            matriculados(request, secciones, contexto)
        else:
            rendimiento(request, secciones, contexto)
    return render(request, 'reporte.html', contexto)


def matriculados(request, secciones, contexto):
    opciones = secciones.select_related('id_docente', 'id_asignatura').order_by(
        'id_asignatura__nombre', 'codigo_seccion'
    )
    seccion = seleccion(opciones, request.GET.get('seccion'))
    contexto.update(opciones=opciones, seccion=seccion)
    if not seccion:
        return
    filas = Matriculas.objects.filter(id_seccion=seccion).exclude(
        estado='retirada'
    ).select_related('id_estudiante__id_carrera').order_by(
        'id_estudiante__apellidos', 'id_estudiante__nombres'
    )
    total = len(filas)
    cupo = seccion.cupo_maximo
    porcentaje = 100 * total / cupo if cupo else 0
    contexto.update(filas=filas, total=total, disponibles=max(0, cupo - total),
                    ocupacion=porcentaje, barra=min(100, round(porcentaje)))


def rendimiento(request, secciones, contexto):
    registros = Matriculas.objects.filter(id_seccion__in=secciones).exclude(estado='retirada')
    carreras = Carreras.objects.filter(
        pk__in=registros.values('id_estudiante__id_carrera')
    ).order_by('nombre')
    carrera = seleccion(carreras, request.GET.get('carrera'))
    if carrera:
        registros = registros.filter(id_estudiante__id_carrera=carrera)
    nota = 'calificaciones__nota_final'
    medidas = dict(
        total=Count('pk'),
        aprobadas=Count('pk', filter=Q(estado='aprobada')),
        reprobadas=Count('pk', filter=Q(estado='reprobada')),
        promedio=Avg(nota),
    )
    resumen = registros.aggregate(**medidas, minima=Min(nota), maxima=Max(nota), notas=Count(nota))
    evaluadas = resumen['aprobadas'] + resumen['reprobadas']
    if evaluadas:
        resumen['tasa'] = 100 * resumen['aprobadas'] / evaluadas
        resumen['rechazo'] = 100 - resumen['tasa']
        resumen['barra'] = round(resumen['tasa'])
    filas = registros.values(
        codigo=F('id_seccion__id_asignatura__codigo'),
        nombre=F('id_seccion__id_asignatura__nombre'),
    ).annotate(**medidas).order_by('nombre', 'codigo')
    contexto.update(carreras=carreras, carrera=carrera, resumen=resumen, filas=filas)
