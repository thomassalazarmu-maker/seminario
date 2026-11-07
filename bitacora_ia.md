# Bitácora de uso de IA

Proyecto: FitBarrio, sistema de gestión para un gimnasio de barrio
Estudiante: Thomas Salazar Murcia
Funcionalidad: HU-04 Registrar asistencia
Asistente usado: Claude (Anthropic), modo chat

## Entradas

### Entrada 1

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Le pedí a Claude armar la funcionalidad de la semana 5 a partir de mi documento de diseño. Sugirió HU-04 (registrar asistencia) porque es una función pequeña con reglas claras y casos límite.
- **Decisión:** Aceptada
- **Por qué:** La regla «solo entra quien tiene membresía vigente» es pequeña, se puede probar sin base de datos y sale del criterio de la API (403 membresía vencida, 404 socio no existe).
- **Verificación:** Revisé que la historia y los códigos 403 y 404 coinciden con la tabla de la API de mi documento de diseño.
- **Commit relacionado:** f783fde «Contrato de HU-04 en el README»

### Entrada 2

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Claude propuso que la función recibiera la fecha y hora como parámetro (`ahora`) en vez de llamar a `datetime.now()` adentro.
- **Decisión:** Aceptada
- **Por qué:** Así las pruebas usan fechas fijas y no dependen del día en que se ejecutan, sobre todo para los casos del último día y el día siguiente al vencimiento.
- **Verificación:** Las pruebas de límite (`fecha_fin == hoy` y `fecha_fin == ayer`) usan fechas fijas y dan el mismo resultado siempre.
- **Commit relacionado:** 5fef4f6 «Pruebas de asistencia (en rojo)»

### Entrada 3

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Claude escribió la primera versión de `registrar_asistencia` validando el id con `isinstance(socio_id, int)`.
- **Decisión:** Aceptada con cambios
- **Por qué:** En Python `True` es un `int`, así que la validación dejaba pasar `True` como id y la prueba `test_socio_id_invalido[True]` falló (lanzaba `SocioNoExiste` en vez de `ValueError`). Agregué la exclusión explícita de `bool`.
- **Verificación:** Corrí `pytest`: antes 1 falló y 14 pasaron; después de la corrección pasaron las 15.
- **Commit relacionado:** 75a0bd5 «Implementación de registrar_asistencia (pruebas en verde)»

### Entrada 4

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Claude consideró hacer que la función consultara PostgreSQL (con SQLAlchemy y Flask) y guardara la asistencia directamente.
- **Decisión:** Rechazada
- **Por qué:** Mezclaría la regla de negocio con la base de datos y haría las pruebas lentas y más difíciles de escribir. La tarea pide una función pequeña con sus casos límite; guardar la asistencia le corresponde a la capa de la API, que viene en otra semana. Mi README lo deja como supuesto.
- **Verificación:** Las 15 pruebas corren en 0,02 segundos sin base de datos ni dependencias aparte de pytest.
- **Commit relacionado:** 75a0bd5 «Implementación de registrar_asistencia (pruebas en verde)»

### Entrada 5

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Para el refactor, Claude propuso extraer `_esta_vigente` y `_es_entero_positivo`, usar la constante `ESTADO_ACTIVA` en vez del texto `"activa"` repetido y cambiar el bucle con bandera `vigente = False` por `any(...)`.
- **Decisión:** Aceptada
- **Por qué:** Elimina el valor mágico, da nombres que explican la regla y hace la función principal más corta y fácil de leer.
- **Verificación:** No toqué `tests/`; `git diff` de la carpeta de pruebas está vacío y las 15 pruebas siguen pasando.
- **Commit relacionado:** f94691b «Refactor: extrae _esta_vigente y _es_entero_positivo...»

## Resumen

| Decisión | Cantidad |
|---|---|
| Aceptadas | 3 |
| Aceptadas con cambios | 1 |
| Rechazadas | 1 |

## Errores que atraparon las pruebas

La primera versión del código validaba el id con `isinstance(socio_id, int)`. La prueba `test_socio_id_invalido[True]` falló porque en Python `True` es un entero y la función lanzó `SocioNoExiste` en lugar de `ValueError`. Lo corregí excluyendo `bool` en la validación y, al refactorizar, lo dejé documentado con un comentario en `_es_entero_positivo`.

## Reflexión final (5 a 8 líneas)

El asistente me ayudó más a ordenar el trabajo: me propuso una historia pequeña (HU-04), me ayudó a escribir el contrato con sus casos límite y generó la primera versión del código y del refactor. Lo que más valoro es que las pruebas estaban escritas antes, así que pude comprobar el código del asistente en vez de confiar en él. El error que atraparon mis pruebas fue que la primera versión aceptaba `True` como id de socio, porque en Python `True` es un entero; la prueba `test_socio_id_invalido[True]` falló y lo corregí. También rechacé la idea de conectar la función a la base de datos, porque mezclaba la regla de negocio con el almacenamiento. En la próxima funcionalidad empezaría antes, para no hacerlo todo el último día, y leería y probaría a mano cada parte del código que genere el asistente antes de aceptarla, para poder explicarla sin ayuda. Además, anotaría la bitácora a medida que avanzo en lugar de reconstruirla al final.
