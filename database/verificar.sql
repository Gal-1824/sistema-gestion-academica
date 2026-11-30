-- El esquema de la Actividad 3.1 contiene estas 11 tablas.
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
  AND table_type = 'BASE TABLE'
  AND table_name IN (
    'asignaturas', 'calificaciones', 'carreras', 'docentes', 'estudiantes',
    'facultades', 'matriculas', 'periodos_academicos', 'plan_estudio',
    'secciones', 'usuarios'
  )
ORDER BY table_name;
