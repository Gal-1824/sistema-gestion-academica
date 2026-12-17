# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models
from django.utils import timezone

ESTADOS = [('activo', 'Activo'), ('inactivo', 'Inactivo')]


class Asignaturas(models.Model):
    id_asignatura = models.BigAutoField(primary_key=True)
    codigo = models.CharField(unique=True, max_length=10)
    nombre = models.CharField(max_length=100)
    unidades_valorativas = models.SmallIntegerField()
    horas_teoricas = models.SmallIntegerField(default=0)
    horas_practicas = models.SmallIntegerField(default=0)
    descripcion = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=10, default='activo', choices=ESTADOS)

    class Meta:
        managed = False
        db_table = 'asignaturas'

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Calificaciones(models.Model):
    id_calificacion = models.BigAutoField(primary_key=True)
    id_matricula = models.OneToOneField('Matriculas', models.DO_NOTHING, db_column='id_matricula')
    parcial_1 = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    parcial_2 = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    examen_final = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    nota_final = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    fecha_registro = models.DateTimeField(default=timezone.now)

    class Meta:
        managed = False
        db_table = 'calificaciones'

    def __str__(self):
        return f"Calificación #{self.pk}"


class Carreras(models.Model):
    id_carrera = models.BigAutoField(primary_key=True)
    codigo = models.CharField(unique=True, max_length=10)
    nombre = models.CharField(max_length=100)
    id_facultad = models.ForeignKey('Facultades', models.DO_NOTHING, db_column='id_facultad')
    grado_academico = models.CharField(max_length=20, choices=[
        ('tecnico', 'Técnico'), ('licenciatura', 'Licenciatura'),
        ('ingenieria', 'Ingeniería'), ('maestria', 'Maestría')])
    duracion_periodos = models.SmallIntegerField()
    total_uv = models.SmallIntegerField()
    descripcion = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=10, default='activo', choices=ESTADOS)

    class Meta:
        managed = False
        db_table = 'carreras'

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Docentes(models.Model):
    id_docente = models.BigAutoField(primary_key=True)
    id_usuario = models.OneToOneField('Usuarios', models.DO_NOTHING, db_column='id_usuario')
    codigo_docente = models.CharField(unique=True, max_length=15)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    identidad = models.CharField(unique=True, max_length=15)
    correo_institucional = models.CharField(unique=True, max_length=100)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    grado_academico = models.CharField(max_length=20, choices=[
        ('licenciatura', 'Licenciatura'), ('maestria', 'Maestría'), ('doctorado', 'Doctorado')])
    id_facultad = models.ForeignKey('Facultades', models.DO_NOTHING, db_column='id_facultad')
    fecha_contratacion = models.DateField()
    estado = models.CharField(max_length=10, default='activo', choices=ESTADOS)

    class Meta:
        managed = False
        db_table = 'docentes'

    def __str__(self):
        return f"{self.codigo_docente} - {self.nombres} {self.apellidos}"


class Estudiantes(models.Model):
    id_estudiante = models.BigAutoField(primary_key=True)
    id_usuario = models.OneToOneField('Usuarios', models.DO_NOTHING, db_column='id_usuario')
    numero_cuenta = models.CharField(unique=True, max_length=15)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    identidad = models.CharField(unique=True, max_length=15)
    fecha_nacimiento = models.DateField()
    telefono = models.CharField(max_length=20, blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)
    id_carrera = models.ForeignKey(Carreras, models.DO_NOTHING, db_column='id_carrera')
    fecha_ingreso = models.DateField()
    indice_academico = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    estado = models.CharField(max_length=15, default='activo', choices=[
        ('activo', 'Activo'), ('inactivo', 'Inactivo'),
        ('egresado', 'Egresado'), ('graduado', 'Graduado')])

    class Meta:
        managed = False
        db_table = 'estudiantes'

    def __str__(self):
        return f"{self.numero_cuenta} - {self.nombres} {self.apellidos}"


class Facultades(models.Model):
    id_facultad = models.BigAutoField(primary_key=True)
    codigo = models.CharField(unique=True, max_length=10)
    nombre = models.CharField(unique=True, max_length=100)
    decano = models.CharField(max_length=100, blank=True, null=True)
    descripcion = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=10, default='activo', choices=ESTADOS)

    class Meta:
        managed = False
        db_table = 'facultades'

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Matriculas(models.Model):
    id_matricula = models.BigAutoField(primary_key=True)
    id_estudiante = models.ForeignKey(Estudiantes, models.DO_NOTHING, db_column='id_estudiante')
    id_seccion = models.ForeignKey('Secciones', models.DO_NOTHING, db_column='id_seccion')
    fecha_matricula = models.DateTimeField(default=timezone.now)
    estado = models.CharField(max_length=15, default='activa', choices=[
        ('activa', 'Activa'), ('retirada', 'Retirada'),
        ('aprobada', 'Aprobada'), ('reprobada', 'Reprobada')])

    class Meta:
        managed = False
        db_table = 'matriculas'
        unique_together = (('id_estudiante', 'id_seccion'),)

    def __str__(self):
        return f"{self.id_estudiante.numero_cuenta} · {self.id_seccion}"


class PeriodosAcademicos(models.Model):
    id_periodo = models.BigAutoField(primary_key=True)
    nombre = models.CharField(unique=True, max_length=50)
    anio = models.SmallIntegerField()
    numero_periodo = models.SmallIntegerField()
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    fecha_limite_matricula = models.DateField()
    estado = models.CharField(max_length=20, default='planificado', choices=[
        ('planificado', 'Planificado'), ('matricula_abierta', 'Matrícula abierta'),
        ('en_curso', 'En curso'), ('cerrado', 'Cerrado')])

    class Meta:
        managed = False
        db_table = 'periodos_academicos'
        unique_together = (('anio', 'numero_periodo'),)

    def __str__(self):
        return self.nombre


class PlanEstudio(models.Model):
    id_plan = models.BigAutoField(primary_key=True)
    id_carrera = models.ForeignKey(Carreras, models.DO_NOTHING, db_column='id_carrera')
    id_asignatura = models.ForeignKey(Asignaturas, models.DO_NOTHING, db_column='id_asignatura')
    periodo_sugerido = models.SmallIntegerField()
    obligatoria = models.BooleanField(default=True)
    id_prerrequisito = models.ForeignKey(Asignaturas, models.DO_NOTHING, db_column='id_prerrequisito',
                                         related_name='planestudio_id_prerrequisito_set',
                                         blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'plan_estudio'
        unique_together = (('id_carrera', 'id_asignatura'),)

    def __str__(self):
        return f"{self.id_carrera.codigo} / {self.id_asignatura.codigo}"


class Secciones(models.Model):
    id_seccion = models.BigAutoField(primary_key=True)
    id_asignatura = models.ForeignKey(Asignaturas, models.DO_NOTHING, db_column='id_asignatura')
    id_docente = models.ForeignKey(Docentes, models.DO_NOTHING, db_column='id_docente')
    id_periodo = models.ForeignKey(PeriodosAcademicos, models.DO_NOTHING, db_column='id_periodo')
    codigo_seccion = models.CharField(max_length=10)
    horario = models.CharField(max_length=50)
    aula = models.CharField(max_length=30, blank=True, null=True)
    modalidad = models.CharField(max_length=15, default='presencial', choices=[
        ('presencial', 'Presencial'), ('virtual', 'Virtual'), ('hibrida', 'Híbrida')])
    cupo_maximo = models.SmallIntegerField()

    class Meta:
        managed = False
        db_table = 'secciones'
        unique_together = (('id_asignatura', 'id_periodo', 'codigo_seccion'),)

    def __str__(self):
        return f"{self.id_asignatura.codigo}-{self.codigo_seccion} ({self.id_periodo.nombre})"


class Usuarios(models.Model):
    id_usuario = models.BigAutoField(primary_key=True)
    nombre_usuario = models.CharField(unique=True, max_length=50)
    correo = models.CharField(unique=True, max_length=100)
    contrasena = models.CharField(max_length=255)
    rol = models.CharField(max_length=20, choices=[
        ('administrador', 'Administrador'), ('docente', 'Docente'),
        ('estudiante', 'Estudiante')])
    activo = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(default=timezone.now)

    class Meta:
        managed = False
        db_table = 'usuarios'

    def __str__(self):
        return self.nombre_usuario

