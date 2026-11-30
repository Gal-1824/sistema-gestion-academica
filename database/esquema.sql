-- Esquema recuperado del respaldo original (11 tablas sin registros).
BEGIN;

CREATE TABLE public.asignaturas (
    id_asignatura bigint NOT NULL,
    codigo character varying(10) NOT NULL,
    nombre character varying(100) NOT NULL,
    unidades_valorativas smallint NOT NULL,
    horas_teoricas smallint DEFAULT 0 NOT NULL,
    horas_practicas smallint DEFAULT 0 NOT NULL,
    descripcion text,
    estado character varying(10) DEFAULT 'activo'::character varying NOT NULL,
    CONSTRAINT chk_asignaturas_estado CHECK (((estado)::text = ANY ((ARRAY['activo'::character varying, 'inactivo'::character varying])::text[]))),
    CONSTRAINT chk_asignaturas_hp CHECK ((horas_practicas >= 0)),
    CONSTRAINT chk_asignaturas_ht CHECK ((horas_teoricas >= 0)),
    CONSTRAINT chk_asignaturas_uv CHECK (((unidades_valorativas >= 1) AND (unidades_valorativas <= 10)))
);

CREATE SEQUENCE public.asignaturas_id_asignatura_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.asignaturas_id_asignatura_seq OWNED BY public.asignaturas.id_asignatura;

CREATE TABLE public.calificaciones (
    id_calificacion bigint NOT NULL,
    id_matricula bigint NOT NULL,
    parcial_1 numeric(5,2),
    parcial_2 numeric(5,2),
    examen_final numeric(5,2),
    nota_final numeric(5,2),
    observaciones text,
    fecha_registro timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT chk_calif_examen_final CHECK (((examen_final >= (0)::numeric) AND (examen_final <= (100)::numeric))),
    CONSTRAINT chk_calif_nota_final CHECK (((nota_final >= (0)::numeric) AND (nota_final <= (100)::numeric))),
    CONSTRAINT chk_calif_parcial_1 CHECK (((parcial_1 >= (0)::numeric) AND (parcial_1 <= (100)::numeric))),
    CONSTRAINT chk_calif_parcial_2 CHECK (((parcial_2 >= (0)::numeric) AND (parcial_2 <= (100)::numeric)))
);

CREATE SEQUENCE public.calificaciones_id_calificacion_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.calificaciones_id_calificacion_seq OWNED BY public.calificaciones.id_calificacion;

CREATE TABLE public.carreras (
    id_carrera bigint NOT NULL,
    codigo character varying(10) NOT NULL,
    nombre character varying(100) NOT NULL,
    id_facultad bigint NOT NULL,
    grado_academico character varying(20) NOT NULL,
    duracion_periodos smallint NOT NULL,
    total_uv smallint NOT NULL,
    descripcion text,
    estado character varying(10) DEFAULT 'activo'::character varying NOT NULL,
    CONSTRAINT chk_carreras_duracion CHECK ((duracion_periodos > 0)),
    CONSTRAINT chk_carreras_estado CHECK (((estado)::text = ANY ((ARRAY['activo'::character varying, 'inactivo'::character varying])::text[]))),
    CONSTRAINT chk_carreras_grado CHECK (((grado_academico)::text = ANY ((ARRAY['tecnico'::character varying, 'licenciatura'::character varying, 'ingenieria'::character varying, 'maestria'::character varying])::text[]))),
    CONSTRAINT chk_carreras_uv CHECK ((total_uv > 0))
);

CREATE SEQUENCE public.carreras_id_carrera_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.carreras_id_carrera_seq OWNED BY public.carreras.id_carrera;

CREATE TABLE public.docentes (
    id_docente bigint NOT NULL,
    id_usuario bigint NOT NULL,
    codigo_docente character varying(15) NOT NULL,
    nombres character varying(100) NOT NULL,
    apellidos character varying(100) NOT NULL,
    identidad character varying(15) NOT NULL,
    correo_institucional character varying(100) NOT NULL,
    telefono character varying(20),
    grado_academico character varying(20) NOT NULL,
    id_facultad bigint NOT NULL,
    fecha_contratacion date NOT NULL,
    estado character varying(10) DEFAULT 'activo'::character varying NOT NULL,
    CONSTRAINT chk_docentes_estado CHECK (((estado)::text = ANY ((ARRAY['activo'::character varying, 'inactivo'::character varying])::text[]))),
    CONSTRAINT chk_docentes_grado CHECK (((grado_academico)::text = ANY ((ARRAY['licenciatura'::character varying, 'maestria'::character varying, 'doctorado'::character varying])::text[])))
);

CREATE SEQUENCE public.docentes_id_docente_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.docentes_id_docente_seq OWNED BY public.docentes.id_docente;

CREATE TABLE public.estudiantes (
    id_estudiante bigint NOT NULL,
    id_usuario bigint NOT NULL,
    numero_cuenta character varying(15) NOT NULL,
    nombres character varying(100) NOT NULL,
    apellidos character varying(100) NOT NULL,
    identidad character varying(15) NOT NULL,
    fecha_nacimiento date NOT NULL,
    telefono character varying(20),
    direccion text,
    id_carrera bigint NOT NULL,
    fecha_ingreso date NOT NULL,
    indice_academico numeric(5,2) DEFAULT 0 NOT NULL,
    estado character varying(15) DEFAULT 'activo'::character varying NOT NULL,
    CONSTRAINT chk_estudiantes_estado CHECK (((estado)::text = ANY ((ARRAY['activo'::character varying, 'inactivo'::character varying, 'egresado'::character varying, 'graduado'::character varying])::text[]))),
    CONSTRAINT chk_estudiantes_indice CHECK (((indice_academico >= (0)::numeric) AND (indice_academico <= (100)::numeric)))
);

CREATE SEQUENCE public.estudiantes_id_estudiante_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.estudiantes_id_estudiante_seq OWNED BY public.estudiantes.id_estudiante;

CREATE TABLE public.facultades (
    id_facultad bigint NOT NULL,
    codigo character varying(10) NOT NULL,
    nombre character varying(100) NOT NULL,
    decano character varying(100),
    descripcion text,
    estado character varying(10) DEFAULT 'activo'::character varying NOT NULL,
    CONSTRAINT chk_facultades_estado CHECK (((estado)::text = ANY ((ARRAY['activo'::character varying, 'inactivo'::character varying])::text[])))
);

CREATE SEQUENCE public.facultades_id_facultad_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.facultades_id_facultad_seq OWNED BY public.facultades.id_facultad;

CREATE TABLE public.matriculas (
    id_matricula bigint NOT NULL,
    id_estudiante bigint NOT NULL,
    id_seccion bigint NOT NULL,
    fecha_matricula timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    estado character varying(15) DEFAULT 'activa'::character varying NOT NULL,
    CONSTRAINT chk_matriculas_estado CHECK (((estado)::text = ANY ((ARRAY['activa'::character varying, 'retirada'::character varying, 'aprobada'::character varying, 'reprobada'::character varying])::text[])))
);

CREATE SEQUENCE public.matriculas_id_matricula_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.matriculas_id_matricula_seq OWNED BY public.matriculas.id_matricula;

CREATE TABLE public.periodos_academicos (
    id_periodo bigint NOT NULL,
    nombre character varying(50) NOT NULL,
    anio smallint NOT NULL,
    numero_periodo smallint NOT NULL,
    fecha_inicio date NOT NULL,
    fecha_fin date NOT NULL,
    fecha_limite_matricula date NOT NULL,
    estado character varying(20) DEFAULT 'planificado'::character varying NOT NULL,
    CONSTRAINT chk_periodos_anio CHECK ((anio >= 2000)),
    CONSTRAINT chk_periodos_estado CHECK (((estado)::text = ANY ((ARRAY['planificado'::character varying, 'matricula_abierta'::character varying, 'en_curso'::character varying, 'cerrado'::character varying])::text[]))),
    CONSTRAINT chk_periodos_fechas CHECK ((fecha_fin > fecha_inicio)),
    CONSTRAINT chk_periodos_numero CHECK (((numero_periodo >= 1) AND (numero_periodo <= 3)))
);

CREATE SEQUENCE public.periodos_academicos_id_periodo_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.periodos_academicos_id_periodo_seq OWNED BY public.periodos_academicos.id_periodo;

CREATE TABLE public.plan_estudio (
    id_plan bigint NOT NULL,
    id_carrera bigint NOT NULL,
    id_asignatura bigint NOT NULL,
    periodo_sugerido smallint NOT NULL,
    obligatoria boolean DEFAULT true NOT NULL,
    id_prerrequisito bigint,
    CONSTRAINT chk_plan_periodo CHECK ((periodo_sugerido > 0)),
    CONSTRAINT chk_plan_prerrequisito CHECK (((id_prerrequisito IS NULL) OR (id_prerrequisito <> id_asignatura)))
);

CREATE SEQUENCE public.plan_estudio_id_plan_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.plan_estudio_id_plan_seq OWNED BY public.plan_estudio.id_plan;

CREATE TABLE public.secciones (
    id_seccion bigint NOT NULL,
    id_asignatura bigint NOT NULL,
    id_docente bigint NOT NULL,
    id_periodo bigint NOT NULL,
    codigo_seccion character varying(10) NOT NULL,
    horario character varying(50) NOT NULL,
    aula character varying(30),
    modalidad character varying(15) DEFAULT 'presencial'::character varying NOT NULL,
    cupo_maximo smallint NOT NULL,
    CONSTRAINT chk_secciones_cupo CHECK ((cupo_maximo > 0)),
    CONSTRAINT chk_secciones_modalidad CHECK (((modalidad)::text = ANY ((ARRAY['presencial'::character varying, 'virtual'::character varying, 'hibrida'::character varying])::text[])))
);

CREATE SEQUENCE public.secciones_id_seccion_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.secciones_id_seccion_seq OWNED BY public.secciones.id_seccion;

CREATE TABLE public.usuarios (
    id_usuario bigint NOT NULL,
    nombre_usuario character varying(50) NOT NULL,
    correo character varying(100) NOT NULL,
    contrasena character varying(255) NOT NULL,
    rol character varying(20) NOT NULL,
    activo boolean DEFAULT true NOT NULL,
    fecha_registro timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT chk_usuarios_rol CHECK (((rol)::text = ANY ((ARRAY['administrador'::character varying, 'docente'::character varying, 'estudiante'::character varying])::text[])))
);

CREATE SEQUENCE public.usuarios_id_usuario_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE public.usuarios_id_usuario_seq OWNED BY public.usuarios.id_usuario;

ALTER TABLE ONLY public.asignaturas ALTER COLUMN id_asignatura SET DEFAULT nextval('public.asignaturas_id_asignatura_seq'::regclass);

ALTER TABLE ONLY public.calificaciones ALTER COLUMN id_calificacion SET DEFAULT nextval('public.calificaciones_id_calificacion_seq'::regclass);

ALTER TABLE ONLY public.carreras ALTER COLUMN id_carrera SET DEFAULT nextval('public.carreras_id_carrera_seq'::regclass);

ALTER TABLE ONLY public.docentes ALTER COLUMN id_docente SET DEFAULT nextval('public.docentes_id_docente_seq'::regclass);

ALTER TABLE ONLY public.estudiantes ALTER COLUMN id_estudiante SET DEFAULT nextval('public.estudiantes_id_estudiante_seq'::regclass);

ALTER TABLE ONLY public.facultades ALTER COLUMN id_facultad SET DEFAULT nextval('public.facultades_id_facultad_seq'::regclass);

ALTER TABLE ONLY public.matriculas ALTER COLUMN id_matricula SET DEFAULT nextval('public.matriculas_id_matricula_seq'::regclass);

ALTER TABLE ONLY public.periodos_academicos ALTER COLUMN id_periodo SET DEFAULT nextval('public.periodos_academicos_id_periodo_seq'::regclass);

ALTER TABLE ONLY public.plan_estudio ALTER COLUMN id_plan SET DEFAULT nextval('public.plan_estudio_id_plan_seq'::regclass);

ALTER TABLE ONLY public.secciones ALTER COLUMN id_seccion SET DEFAULT nextval('public.secciones_id_seccion_seq'::regclass);

ALTER TABLE ONLY public.usuarios ALTER COLUMN id_usuario SET DEFAULT nextval('public.usuarios_id_usuario_seq'::regclass);

SELECT pg_catalog.setval('public.asignaturas_id_asignatura_seq', 1, false);

SELECT pg_catalog.setval('public.calificaciones_id_calificacion_seq', 1, false);

SELECT pg_catalog.setval('public.carreras_id_carrera_seq', 1, false);

SELECT pg_catalog.setval('public.docentes_id_docente_seq', 1, false);

SELECT pg_catalog.setval('public.estudiantes_id_estudiante_seq', 1, false);

SELECT pg_catalog.setval('public.facultades_id_facultad_seq', 1, false);

SELECT pg_catalog.setval('public.matriculas_id_matricula_seq', 1, false);

SELECT pg_catalog.setval('public.periodos_academicos_id_periodo_seq', 1, false);

SELECT pg_catalog.setval('public.plan_estudio_id_plan_seq', 1, false);

SELECT pg_catalog.setval('public.secciones_id_seccion_seq', 1, false);

SELECT pg_catalog.setval('public.usuarios_id_usuario_seq', 1, false);

ALTER TABLE ONLY public.asignaturas
    ADD CONSTRAINT asignaturas_codigo_key UNIQUE (codigo);

ALTER TABLE ONLY public.asignaturas
    ADD CONSTRAINT asignaturas_pkey PRIMARY KEY (id_asignatura);

ALTER TABLE ONLY public.calificaciones
    ADD CONSTRAINT calificaciones_id_matricula_key UNIQUE (id_matricula);

ALTER TABLE ONLY public.calificaciones
    ADD CONSTRAINT calificaciones_pkey PRIMARY KEY (id_calificacion);

ALTER TABLE ONLY public.carreras
    ADD CONSTRAINT carreras_codigo_key UNIQUE (codigo);

ALTER TABLE ONLY public.carreras
    ADD CONSTRAINT carreras_pkey PRIMARY KEY (id_carrera);

ALTER TABLE ONLY public.docentes
    ADD CONSTRAINT docentes_codigo_docente_key UNIQUE (codigo_docente);

ALTER TABLE ONLY public.docentes
    ADD CONSTRAINT docentes_correo_institucional_key UNIQUE (correo_institucional);

ALTER TABLE ONLY public.docentes
    ADD CONSTRAINT docentes_id_usuario_key UNIQUE (id_usuario);

ALTER TABLE ONLY public.docentes
    ADD CONSTRAINT docentes_identidad_key UNIQUE (identidad);

ALTER TABLE ONLY public.docentes
    ADD CONSTRAINT docentes_pkey PRIMARY KEY (id_docente);

ALTER TABLE ONLY public.estudiantes
    ADD CONSTRAINT estudiantes_id_usuario_key UNIQUE (id_usuario);

ALTER TABLE ONLY public.estudiantes
    ADD CONSTRAINT estudiantes_identidad_key UNIQUE (identidad);

ALTER TABLE ONLY public.estudiantes
    ADD CONSTRAINT estudiantes_numero_cuenta_key UNIQUE (numero_cuenta);

ALTER TABLE ONLY public.estudiantes
    ADD CONSTRAINT estudiantes_pkey PRIMARY KEY (id_estudiante);

ALTER TABLE ONLY public.facultades
    ADD CONSTRAINT facultades_codigo_key UNIQUE (codigo);

ALTER TABLE ONLY public.facultades
    ADD CONSTRAINT facultades_nombre_key UNIQUE (nombre);

ALTER TABLE ONLY public.facultades
    ADD CONSTRAINT facultades_pkey PRIMARY KEY (id_facultad);

ALTER TABLE ONLY public.matriculas
    ADD CONSTRAINT matriculas_pkey PRIMARY KEY (id_matricula);

ALTER TABLE ONLY public.periodos_academicos
    ADD CONSTRAINT periodos_academicos_nombre_key UNIQUE (nombre);

ALTER TABLE ONLY public.periodos_academicos
    ADD CONSTRAINT periodos_academicos_pkey PRIMARY KEY (id_periodo);

ALTER TABLE ONLY public.plan_estudio
    ADD CONSTRAINT plan_estudio_pkey PRIMARY KEY (id_plan);

ALTER TABLE ONLY public.secciones
    ADD CONSTRAINT secciones_pkey PRIMARY KEY (id_seccion);

ALTER TABLE ONLY public.matriculas
    ADD CONSTRAINT uq_matriculas_estudiante_seccion UNIQUE (id_estudiante, id_seccion);

ALTER TABLE ONLY public.periodos_academicos
    ADD CONSTRAINT uq_periodos_anio_numero UNIQUE (anio, numero_periodo);

ALTER TABLE ONLY public.plan_estudio
    ADD CONSTRAINT uq_plan_carrera_asignatura UNIQUE (id_carrera, id_asignatura);

ALTER TABLE ONLY public.secciones
    ADD CONSTRAINT uq_secciones_asig_periodo_codigo UNIQUE (id_asignatura, id_periodo, codigo_seccion);

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_correo_key UNIQUE (correo);

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_nombre_usuario_key UNIQUE (nombre_usuario);

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_pkey PRIMARY KEY (id_usuario);

ALTER TABLE ONLY public.calificaciones
    ADD CONSTRAINT fk_calificaciones_matricula FOREIGN KEY (id_matricula) REFERENCES public.matriculas(id_matricula) ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY public.carreras
    ADD CONSTRAINT fk_carreras_facultad FOREIGN KEY (id_facultad) REFERENCES public.facultades(id_facultad) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE ONLY public.docentes
    ADD CONSTRAINT fk_docentes_facultad FOREIGN KEY (id_facultad) REFERENCES public.facultades(id_facultad) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE ONLY public.docentes
    ADD CONSTRAINT fk_docentes_usuario FOREIGN KEY (id_usuario) REFERENCES public.usuarios(id_usuario) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE ONLY public.estudiantes
    ADD CONSTRAINT fk_estudiantes_carrera FOREIGN KEY (id_carrera) REFERENCES public.carreras(id_carrera) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE ONLY public.estudiantes
    ADD CONSTRAINT fk_estudiantes_usuario FOREIGN KEY (id_usuario) REFERENCES public.usuarios(id_usuario) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE ONLY public.matriculas
    ADD CONSTRAINT fk_matriculas_estudiante FOREIGN KEY (id_estudiante) REFERENCES public.estudiantes(id_estudiante) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE ONLY public.matriculas
    ADD CONSTRAINT fk_matriculas_seccion FOREIGN KEY (id_seccion) REFERENCES public.secciones(id_seccion) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE ONLY public.plan_estudio
    ADD CONSTRAINT fk_plan_asignatura FOREIGN KEY (id_asignatura) REFERENCES public.asignaturas(id_asignatura) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE ONLY public.plan_estudio
    ADD CONSTRAINT fk_plan_carrera FOREIGN KEY (id_carrera) REFERENCES public.carreras(id_carrera) ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY public.plan_estudio
    ADD CONSTRAINT fk_plan_prerrequisito FOREIGN KEY (id_prerrequisito) REFERENCES public.asignaturas(id_asignatura) ON UPDATE CASCADE ON DELETE SET NULL;

ALTER TABLE ONLY public.secciones
    ADD CONSTRAINT fk_secciones_asignatura FOREIGN KEY (id_asignatura) REFERENCES public.asignaturas(id_asignatura) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE ONLY public.secciones
    ADD CONSTRAINT fk_secciones_docente FOREIGN KEY (id_docente) REFERENCES public.docentes(id_docente) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE ONLY public.secciones
    ADD CONSTRAINT fk_secciones_periodo FOREIGN KEY (id_periodo) REFERENCES public.periodos_academicos(id_periodo) ON UPDATE CASCADE ON DELETE RESTRICT;

ALTER TABLE public.asignaturas ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.calificaciones ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.carreras ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.docentes ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.estudiantes ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.facultades ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.matriculas ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.periodos_academicos ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.plan_estudio ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.secciones ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.usuarios ENABLE ROW LEVEL SECURITY;
COMMIT;
