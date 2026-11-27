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

El asistente me ayudó sobre todo a escoger una historia pequeña y a armar el contrato y las pruebas.
Escribir las pruebas antes del código me sirvió, porque así pude revisar lo que generó el asistente en vez de confiar a ciegas.
Mis pruebas atraparon un error: el código aceptaba `True` como id de socio porque en Python `True` es un entero.
Rechacé conectar la función a la base de datos para no mezclar la regla de negocio con el almacenamiento.
La próxima vez empezaría antes, leería cada parte del código antes de aceptarla y llenaría la bitácora mientras trabajo.

## Entradas de la semana 6

### Entrada 6

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** Le pedí a Claude una segunda revisión de `asistencia.py`, las pruebas y `requirements.txt` con los criterios de la semana, una tabla de hallazgos con línea y severidad, y la separación entre problemas seguros y sospechas.
- **Decisión:** Aceptada con cambios
- **Por qué:** Entregó 6 hallazgos reales y 3 sospechas; descarté 2 como falsos positivos (`True` como id y la inyección SQL) y dejé 1 como riesgo condicional documentado.
- **Verificación:** Leí cada línea citada. Comprobé en consola que `registrar_asistencia` con `date(2026, 11, 7)` y con un texto lanza `AttributeError`. Busqué claves en el historial con `git log -p`. El informe está en `revision_seguridad.md`.
- **Commit relacionado:** «Completa datos del informe»

### Entrada 7

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** Claude propuso validar `ahora` con `isinstance(ahora, datetime)` y lanzar `ValueError`, y agregar dos pruebas nuevas: `ahora` inválido y membresía que aún no empieza.
- **Decisión:** Aceptada
- **Por qué:** El error `AttributeError` no está en el contrato de la función, y un `date` o un texto no deberían llegar hasta `.date()`. La validación no cambia el comportamiento de ningún caso válido.
- **Verificación:** Las 15 pruebas originales no se tocaron (`git diff` de `tests/` solo muestra líneas agregadas). Corrí `pytest`: pasan las 19 pruebas (15 originales y 4 nuevas) y `ruff` queda sin avisos.
- **Commit relacionado:** a3af5af «Aplica correcciones de revisión»

### Entrada 8

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** Claude señaló que `registrar_asistencia` no verifica el rol del entrenador y que una forma de corregirlo sería agregar un parámetro `rol` obligatorio.
- **Decisión:** Rechazada por ahora
- **Por qué:** El rol viene de la autenticación, que está en la capa de API (otra semana), y un parámetro obligatorio rompería las 15 pruebas originales, que no puedo modificar. Queda como pendiente H-01 con su plan en el informe.
- **Verificación:** Confirmé que todas las pruebas llaman la función con cuatro argumentos. No usé agente de código en esta tarea.
- **Commit relacionado:** «Completa datos del informe»
