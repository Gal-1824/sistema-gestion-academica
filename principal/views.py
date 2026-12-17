from django import forms
from django.contrib import messages
from django.core.paginator import Paginator
from django.db import IntegrityError, models, transaction
from django.db.models import Q
from django.forms import modelform_factory
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.contrib.auth.hashers import make_password, check_password
from . import reportes
from .models import Usuarios
from functools import wraps

from .models import (
    Asignaturas, Calificaciones, Carreras, Docentes, Estudiantes,
    Facultades, Matriculas, PeriodosAcademicos, PlanEstudio, Secciones
)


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
    'facultades': Facultades,
    'carreras': Carreras,
    'asignaturas': Asignaturas,
    'plan-estudio': PlanEstudio,
    'estudiantes': Estudiantes,
    'docentes': Docentes,
    'periodos': PeriodosAcademicos,
    'secciones': Secciones,
    'matriculas': Matriculas,
    'calificaciones': Calificaciones,
}

# Campos que se llenan solos y no se muestran en el formulario.
OCULTOS = ['fecha_matricula', 'fecha_registro']

# Estado que se asigna al dar de baja.
ESTADO_BAJA = {
    'matriculas': 'retirada',
    'periodos': 'cerrado',
}

# Columnas específicas para los listados de estudiantes y docentes.
CAMPOS_PERSONAS = {
    'estudiantes': (
        'numero_cuenta',
        'nombres',
        'apellidos',
        'id_carrera',
        'indice_academico',
        'estado',
    ),
    'docentes': (
        'codigo_docente',
        'nombres',
        'apellidos',
        'correo_institucional',
        'id_facultad',
        'estado',
    ),
}

ETIQUETAS_PERSONAS = {
    'estudiantes': {
        'numero_cuenta': 'Número de cuenta',
        'nombres': 'Nombres',
        'apellidos': 'Apellidos',
        'id_carrera': 'Carrera',
        'indice_academico': 'Índice académico',
        'estado': 'Estado',
    },
    'docentes': {
        'codigo_docente': 'Código docente',
        'nombres': 'Nombres',
        'apellidos': 'Apellidos',
        'correo_institucional': 'Correo institucional',
        'id_facultad': 'Facultad',
        'estado': 'Estado',
    },
}


class FormularioPersonaBase(forms.ModelForm):
    """Campos de acceso para la cuenta asociada a cada persona."""

    nombre_usuario = forms.CharField(
        label='Nombre de usuario',
        max_length=50,
    )
    correo_usuario = forms.EmailField(
        label='Correo para iniciar sesión',
        max_length=100,
    )
    contrasena = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput,
        required=False,
        help_text='En edición, déjala vacía para conservar la actual.',
    )

    rol_usuario = None

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        usuario = (
            self.instance.id_usuario
            if self.instance and self.instance.pk
            else None
        )

        if usuario:
            self.fields['nombre_usuario'].initial = usuario.nombre_usuario
            self.fields['correo_usuario'].initial = usuario.correo
        else:
            self.fields['contrasena'].required = True
            self.fields['contrasena'].help_text = (
                'Define la contraseña inicial para esta cuenta.'
            )

    def clean_nombre_usuario(self):
        nombre = self.cleaned_data['nombre_usuario'].strip()
        usuario = (
            self.instance.id_usuario
            if self.instance and self.instance.pk
            else None
        )

        existentes = Usuarios.objects.filter(
            nombre_usuario__iexact=nombre
        )

        if usuario:
            existentes = existentes.exclude(pk=usuario.pk)

        if existentes.exists():
            raise forms.ValidationError(
                'Ese nombre de usuario ya está registrado.'
            )

        return nombre

    def clean_correo_usuario(self):
        correo = self.cleaned_data['correo_usuario'].strip()
        usuario = (
            self.instance.id_usuario
            if self.instance and self.instance.pk
            else None
        )

        existentes = Usuarios.objects.filter(
            correo__iexact=correo
        )

        if usuario:
            existentes = existentes.exclude(pk=usuario.pk)

        if existentes.exists():
            raise forms.ValidationError(
                'Ese correo ya está asociado a otra cuenta.'
            )

        return correo

    def guardar_usuario(self):
        if self.instance and self.instance.pk:
            usuario = self.instance.id_usuario
        else:
            usuario = Usuarios()

        usuario.nombre_usuario = self.cleaned_data['nombre_usuario']
        usuario.correo = self.cleaned_data['correo_usuario']
        usuario.rol = self.rol_usuario
        usuario.activo = self.cleaned_data.get('estado') != 'inactivo'

        contrasena = self.cleaned_data.get('contrasena')
        if contrasena:
            usuario.contrasena = make_password(contrasena)

        usuario.save()
        return usuario


class EstudianteForm(FormularioPersonaBase):
    rol_usuario = 'estudiante'

    class Meta:
        model = Estudiantes
        fields = [
            'numero_cuenta',
            'nombres',
            'apellidos',
            'identidad',
            'fecha_nacimiento',
            'telefono',
            'direccion',
            'id_carrera',
            'fecha_ingreso',
            'indice_academico',
            'estado',
        ]
        widgets = {
            'fecha_nacimiento': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d',
            ),
            'fecha_ingreso': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d',
            ),
        }
        labels = {
            'id_carrera': 'Carrera',
            'indice_academico': 'Índice académico',
        }


class DocenteForm(FormularioPersonaBase):
    rol_usuario = 'docente'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # El correo institucional también se usará para iniciar sesión.
        self.fields.pop('correo_usuario')
        self.fields['correo_institucional'].help_text = (
            'Este correo también se usará para iniciar sesión.'
        )

    def clean(self):
        cleaned = super().clean()
        correo = cleaned.get('correo_institucional', '').strip()

        if correo:
            usuario = (
                self.instance.id_usuario
                if self.instance and self.instance.pk
                else None
            )

            existentes = Usuarios.objects.filter(
                correo__iexact=correo
            )

            if usuario:
                existentes = existentes.exclude(pk=usuario.pk)

            if existentes.exists():
                self.add_error(
                    'correo_institucional',
                    'Ese correo ya está asociado a otra cuenta.',
                )

            cleaned['correo_usuario'] = correo

        return cleaned

    class Meta:
        model = Docentes
        fields = [
            'codigo_docente',
            'nombres',
            'apellidos',
            'identidad',
            'correo_institucional',
            'telefono',
            'grado_academico',
            'id_facultad',
            'fecha_contratacion',
            'estado',
        ]
        widgets = {
            'fecha_contratacion': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d',
            ),
        }
        labels = {
            'id_facultad': 'Facultad',
            'correo_institucional': 'Correo institucional',
        }


FORMULARIOS_PERSONAS = {
    'estudiantes': EstudianteForm,
    'docentes': DocenteForm,
}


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
        if isinstance(f, models.DateField) and not isinstance(
            f, models.DateTimeField
        ):
            kwargs['widget'] = forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d',
            )

        return f.formfield(**kwargs)

    excluir = [
        f.name for f in modelo._meta.fields
        if f.name in OCULTOS
    ]

    return modelform_factory(
        modelo,
        exclude=excluir,
        formfield_callback=campo,
    )


@requiere_login
def dashboard(request):
    return render(
        request,
        'dashboard.html',
        {'secciones': SECCIONES, 'reportes': {
            clave: titulo for clave, titulo in REPORTES.items()
            if request.session.get('rol') == 'administrador'
            or (clave == 'historial' and request.session.get('rol') == 'estudiante')
            or (clave != 'historial' and request.session.get('rol') == 'docente')
        }},
    )


@requiere_login
def lista(request, seccion):
    modelo = MODELOS.get(seccion) or _404()

    nombres_campos = CAMPOS_PERSONAS.get(seccion)
    if nombres_campos:
        campos = [
            modelo._meta.get_field(nombre)
            for nombre in nombres_campos
        ]
    else:
        campos = modelo._meta.fields[1:7]

    qs = modelo.objects.all().order_by('pk')

    relaciones = [
        campo.name for campo in campos
        if campo.is_relation
    ]
    if relaciones:
        qs = qs.select_related(*relaciones)

    busqueda = request.GET.get('q', '').strip()

    if busqueda:
        condicion = Q()

        for campo in campos:
            if isinstance(campo, (models.CharField, models.TextField)):
                condicion |= Q(
                    **{f'{campo.name}__icontains': busqueda}
                )

        qs = qs.filter(condicion)

    page = Paginator(qs, 15).get_page(request.GET.get('page'))

    filas = []
    for obj in page:
        celdas = []

        for campo in campos:
            if campo.choices:
                valor = getattr(
                    obj,
                    f'get_{campo.name}_display'
                )()
            else:
                valor = getattr(obj, campo.name)

            celdas.append(
                '—' if valor in (None, '') else valor
            )

        filas.append({
            'pk': obj.pk,
            'celdas': celdas,
        })

    columnas = [
        ETIQUETAS_PERSONAS.get(seccion, {}).get(
            campo.name,
            campo.verbose_name.capitalize(),
        )
        for campo in campos
    ]

    return render(request, 'lista.html', {
        'seccion': seccion,
        'titulo': SECCIONES[seccion],
        'q': busqueda,
        'page': page,
        'columnas': columnas,
        'filas': filas,
    })


@requiere_login
def formulario(request, seccion, pk=None):
    modelo = MODELOS.get(seccion) or _404()
    obj = get_object_or_404(modelo, pk=pk) if pk else None

    form_class = FORMULARIOS_PERSONAS.get(seccion)
    if form_class is None:
        form_class = _form_class(modelo)

    form = form_class(request.POST or None, instance=obj)

    if request.method == 'POST' and form.is_valid():
        try:
            if seccion in FORMULARIOS_PERSONAS:
                with transaction.atomic():
                    usuario = form.guardar_usuario()
                    registro = form.save(commit=False)
                    registro.id_usuario = usuario
                    registro.save()
            else:
                form.save()

        except IntegrityError:
            form.add_error(
                None,
                'No se pudo guardar: alguno de los datos ya está registrado.',
            )
        else:
            messages.success(
                request,
                'Registro guardado correctamente.',
            )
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
        with transaction.atomic():
            if hasattr(obj, 'estado'):
                obj.estado = ESTADO_BAJA.get(seccion, 'inactivo')
                obj.save(update_fields=['estado'])

                if seccion in FORMULARIOS_PERSONAS:
                    obj.id_usuario.activo = False
                    obj.id_usuario.save(update_fields=['activo'])
            else:
                obj.delete()

        messages.success(
            request,
            'Operación realizada correctamente.',
        )

    except IntegrityError:
        messages.error(
            request,
            'No se puede eliminar: tiene datos relacionados.',
        )

    return redirect('lista', seccion=seccion)


@requiere_login
def reporte(request, nombre):
    if nombre not in REPORTES:
        raise Http404

    if nombre == 'historial':
        return historial_academico(request)

    return reportes.consultar(request, nombre, REPORTES[nombre])


def historial_academico(request):
    rol = request.session.get('rol')
    if rol not in ('administrador', 'estudiante'):
        raise Http404

    numero_cuenta = request.GET.get('numero_cuenta', '').strip()
    estudiante = None

    if rol == 'estudiante':
        estudiante = (
            Estudiantes.objects
            .select_related('id_carrera')
            .filter(id_usuario_id=request.session.get('usuario_id'))
            .first()
        )
    elif numero_cuenta:
        estudiante = (
            Estudiantes.objects
            .select_related('id_carrera')
            .filter(numero_cuenta__iexact=numero_cuenta)
            .first()
        )
        if estudiante is None:
            messages.error(request, 'No se encontró un estudiante con ese número de cuenta.')

    filas_historial = []
    promedios_periodo = []
    resumen = {
        'materias': 0,
        'aprobadas': 0,
        'reprobadas': 0,
        'en_curso': 0,
        'uv_aprobadas': 0,
        'promedio_notas': None,
        'progreso_carrera': 0,
    }

    if estudiante:
        matriculas = list(
            Matriculas.objects
            .filter(id_estudiante=estudiante)
            .select_related(
                'id_seccion__id_asignatura',
                'id_seccion__id_periodo',
                'id_seccion__id_docente',
            )
            .order_by(
                '-id_seccion__id_periodo__anio',
                '-id_seccion__id_periodo__numero_periodo',
                'id_seccion__id_asignatura__nombre',
            )
        )

        calificaciones = Calificaciones.objects.filter(
            id_matricula_id__in=[matricula.pk for matricula in matriculas]
        )
        calificacion_por_matricula = {
            calificacion.id_matricula_id: calificacion
            for calificacion in calificaciones
        }

        notas = []
        promedios_por_periodo = {}

        for matricula in matriculas:
            seccion = matricula.id_seccion
            asignatura = seccion.id_asignatura
            periodo = seccion.id_periodo
            calificacion = calificacion_por_matricula.get(matricula.pk)
            nota_final = calificacion.nota_final if calificacion else None

            if nota_final is not None:
                nota_float = float(nota_final)
                notas.append(nota_float)
                clave_periodo = (periodo.anio, periodo.numero_periodo)
                datos_periodo = promedios_por_periodo.setdefault(
                    clave_periodo,
                    {'nombre': periodo.nombre, 'total': 0, 'cantidad': 0},
                )
                datos_periodo['total'] += nota_float
                datos_periodo['cantidad'] += 1

            filas_historial.append({
                'asignatura': asignatura.nombre,
                'codigo': asignatura.codigo,
                'periodo': periodo.nombre,
                'docente': f'{seccion.id_docente.nombres} {seccion.id_docente.apellidos}',
                'parcial_1': calificacion.parcial_1 if calificacion else None,
                'parcial_2': calificacion.parcial_2 if calificacion else None,
                'examen_final': calificacion.examen_final if calificacion else None,
                'nota_final': nota_final,
                'estado': matricula.get_estado_display(),
            })

            if matricula.estado == 'aprobada':
                resumen['aprobadas'] += 1
                resumen['uv_aprobadas'] += asignatura.unidades_valorativas
            elif matricula.estado == 'reprobada':
                resumen['reprobadas'] += 1
            elif matricula.estado == 'activa':
                resumen['en_curso'] += 1

        resumen['materias'] = len(matriculas)
        if notas:
            resumen['promedio_notas'] = round(sum(notas) / len(notas), 2)

        for clave_periodo in sorted(promedios_por_periodo):
            datos = promedios_por_periodo[clave_periodo]
            promedio = round(datos['total'] / datos['cantidad'], 1)
            promedios_periodo.append({
                'nombre': datos['nombre'],
                'promedio': promedio,
                'porcentaje': max(0, min(promedio, 100)),
            })

        total_uv = estudiante.id_carrera.total_uv
        if total_uv:
            resumen['progreso_carrera'] = min(
                round(resumen['uv_aprobadas'] / total_uv * 100),
                100,
            )

    return render(request, 'historial_academico.html', {
        'titulo': REPORTES['historial'],
        'estudiante': estudiante,
        'numero_cuenta': numero_cuenta,
        'es_estudiante': rol == 'estudiante',
        'filas_historial': filas_historial,
        'promedios_periodo': promedios_periodo,
        'resumen': resumen,
    })


@requiere_login
def facultades_lista(request):
    facultades = Facultades.objects.all().order_by('id_facultad')
    return render(
        request,
        'facultades/lista.html',
        {'facultades': facultades},
    )


@requiere_login
def facultades_crear(request):
    if request.method == 'POST':
        codigo = request.POST.get('codigo', '').strip()
        nombre = request.POST.get('nombre', '').strip()
        decano = request.POST.get('decano', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()

        if not codigo or not nombre:
            messages.error(
                request,
                'El código y el nombre son obligatorios.',
            )
            return redirect('facultades_crear')

        if Facultades.objects.filter(
            codigo__iexact=codigo
        ).exists():
            messages.error(
                request,
                'Ya existe una facultad con ese código.',
            )
            return redirect('facultades_crear')

        if Facultades.objects.filter(
            nombre__iexact=nombre
        ).exists():
            messages.error(
                request,
                'Ya existe una facultad con ese nombre.',
            )
            return redirect('facultades_crear')

        Facultades.objects.create(
            codigo=codigo,
            nombre=nombre,
            decano=decano or None,
            descripcion=descripcion or None,
            estado='activo',
        )

        messages.success(
            request,
            'Facultad registrada correctamente.',
        )
        return redirect('facultades_lista')

    return render(
        request,
        'facultades/formulario.html',
        {'editando': False},
    )


@requiere_login
def facultades_editar(request, pk):
    facultad = get_object_or_404(Facultades, pk=pk)

    if request.method == 'POST':
        codigo = request.POST.get('codigo', '').strip()
        nombre = request.POST.get('nombre', '').strip()
        decano = request.POST.get('decano', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()

        if not codigo or not nombre:
            messages.error(
                request,
                'El código y el nombre son obligatorios.',
            )
            return redirect('facultades_editar', pk=pk)

        if Facultades.objects.filter(
            codigo__iexact=codigo
        ).exclude(pk=pk).exists():
            messages.error(
                request,
                'Ese código ya pertenece a otra facultad.',
            )
            return redirect('facultades_editar', pk=pk)

        if Facultades.objects.filter(
            nombre__iexact=nombre
        ).exclude(pk=pk).exists():
            messages.error(
                request,
                'Ese nombre ya pertenece a otra facultad.',
            )
            return redirect('facultades_editar', pk=pk)

        facultad.codigo = codigo
        facultad.nombre = nombre
        facultad.decano = decano or None
        facultad.descripcion = descripcion or None
        facultad.save()

        messages.success(
            request,
            'Facultad actualizada correctamente.',
        )
        return redirect('facultades_lista')

    return render(request, 'facultades/formulario.html', {
        'facultad': facultad,
        'editando': True,
    })


@requiere_login
def facultades_desactivar(request, pk):
    facultad = get_object_or_404(Facultades, pk=pk)

    if request.method == 'POST':
        facultad.estado = 'inactivo'
        facultad.save(update_fields=['estado'])
        messages.success(
            request,
            'Facultad desactivada correctamente.',
        )

    return redirect('facultades_lista')


def iniciar_sesion(request):
    if request.session.get('usuario_id'):
        return redirect('dashboard')

    if request.method == 'POST':
        nombre_usuario = request.POST.get(
            'nombre_usuario',
            '',
        ).strip()
        contrasena = request.POST.get('contrasena', '')

        try:
            usuario = Usuarios.objects.get(
                nombre_usuario=nombre_usuario
            )

            if usuario.activo and check_password(
                contrasena,
                usuario.contrasena,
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
            'Usuario o contraseña incorrectos.',
        )

    return render(request, 'login.html')


@require_POST
def cerrar_sesion(request):
    request.session.flush()
    return redirect('login')
