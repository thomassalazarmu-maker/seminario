# Informe de revisión de código y seguridad

Proyecto: FitBarrio
Estudiante: Thomas Salazar Murcia
Fecha: 2026-11-27
Commit revisado: 16e63e3

## 1. Herramientas y criterios

- **Linter:** ruff 0.17.6 con las reglas E, F, B, S. Configuración en pyproject.toml.
- **Auditoría de dependencias:** pip-audit — resultado: sin vulnerabilidades conocidas.
- **Lista de revisión:** la de la semana 6 (corrección y pruebas, diseño y legibilidad, seguridad).
- **Revisión con IA:** Claude (Anthropic), en chat, con el prompt de revisión de la semana (ver sección 3 y entradas 6 a 8 de bitacora_ia.md).

### Puntos de seguridad revisados

| Punto | ¿Aplica? | Resultado |
|---|---|---|
| Inyección (consultas con parámetros) | No, porque el proyecto aún no tiene base de datos ni arma consultas; la función trabaja con un diccionario y una lista en memoria | Sin hallazgos. Se revisa de nuevo cuando llegue la capa de API con PostgreSQL |
| Secretos (código, historial, .gitignore, .env.example) | Sí | Sin claves en el código ni en el historial (`git log -p` buscando password, token, api_key y claves privadas). `.gitignore` incluye `.env` y `*.env`. Faltaba `.env.example`: ver H-06 |
| Contraseñas (scrypt, bcrypt o argon2 con sal) | No, porque el proyecto aún no guarda usuarios ni contraseñas | Sin hallazgos |
| Control de acceso (rol verificado y prueba de abuso) | Sí | Ver H-01 (pendiente). Pruebas de abuso existentes: membresía de otro socio, suspendida, vencida, aún no iniciada, id inválido |
| Dependencias (existen, necesarias, versión fijada, pip-audit) | Sí | Una sola dependencia (pytest), necesaria para las pruebas y fijada en 9.2.0. pip-audit no reporta vulnerabilidades conocidas |

## 2. Tabla de hallazgos

| Id | Archivo y línea | Problema | Categoría (OWASP o tipo) | Severidad | Corrección | Commit |
|---|---|---|---|---|---|---|
| H-01 | fitbarrio/asistencia.py:40 | `registrar_asistencia` no recibe ni verifica el rol; la HU-04 es para el entrenador, así que quien llame la función puede registrar asistencia | A01 Control de acceso roto | Media | Pendiente (ver sección 4) | — |
| H-02 | fitbarrio/asistencia.py:46 | `ahora` no se valida: con un `date` o un texto lanza `AttributeError`, un error fuera del contrato de la función | A04 Diseño inseguro, validación de entradas (CWE-20) | Media | `ValueError` si `ahora` no es `datetime`, con prueba nueva | a3af5af |
| H-03 | requirements.txt:1 | `pytest>=8.0` sin versión fijada | A06 Componentes vulnerables o desactualizados | Baja | Fijar `pytest==9.2.0` | a3af5af |
| H-04 | fitbarrio/asistencia.py:7,11,31,36,40 | Funciones y excepciones sin docstring | Mantenibilidad | Baja | Docstrings con qué hace, qué recibe, qué devuelve y qué errores lanza | a3af5af |
| H-05 | fitbarrio/asistencia.py:37 | Línea de 101 caracteres (E501 con límite 100) y condición difícil de leer | Estilo | Baja | Condición dividida en varias líneas | a3af5af |
| H-06 | raíz del repositorio | No existe `.env.example` | A05 Configuración insegura | Baja | Crear `.env.example` sin valores reales | a3af5af |

**Severidad:** alta (permite acceder o cambiar datos sin permiso, o expone secretos), media (error probable o riesgo con condiciones), baja (estilo o mantenibilidad).

### Avisos del linter no corregidos

| Regla | Archivo y línea | Por qué se mantiene |
|---|---|---|
| S101 | tests/test_asistencia.py (todas las pruebas) | `assert` es la forma normal de comprobar en pytest; se ignora solo en `tests/*` en pyproject.toml |

## 3. Revisión con IA

**Prompt usado:** pedí a Claude revisar `asistencia.py`, las pruebas y `requirements.txt` con los criterios de la semana (corrección y pruebas, diseño y legibilidad, seguridad), una tabla de hallazgos con línea y severidad, y separar los problemas seguros de las sospechas. Registro en bitacora_ia.md, entradas 6 a 8.

| Hallazgo de la IA | ¿Real o falso positivo? | Cómo lo verifiqué |
|---|---|---|
| La función no verifica el rol del entrenador (H-01) | Real | Leí la firma en la línea 40 y la HU-04: no hay parámetro de rol ni permiso |
| `ahora` no se valida (H-02) | Real | En consola, `registrar_asistencia` con `date(2026, 11, 7)` y con un texto lanza `AttributeError` |
| `pytest>=8.0` sin versión fija (H-03) | Real al revisar el commit 16e63e3 | En ese commit `requirements.txt` usaba `>=8.0`; después se fijó en `pytest==9.2.0` |
| Docstrings que faltan (H-04) y línea larga (H-05) | Real | Revisé el archivo; la línea 37 mide 101 caracteres |
| Sospecha: `True` pasa como `socio_id` | Falso positivo | La línea 33 excluye `bool` y la prueba `test_socio_id_invalido` con el valor `True` lo cubre |
| Sospecha: inyección SQL | Falso positivo (no aplica) | Busqué `sql`, `execute` y `select` en el código: no hay base de datos |
| Sospecha: `ahora.date()` con zona horaria distinta a la local puede correr la fecha un día | Real, condicional | Depende de quién llame la función; lo dejé documentado en el docstring y como pendiente |

**Lo que la IA no encontró:** La superficie es una función corta sin entrada ni salida de archivos, red o base de datos, y la IA cubrió los cinco puntos de la lista; no creo que se haya quedado nada importante sin ver.

## 4. Pendientes

| Pendiente | Por qué no se corrigió todavía | Plan |
|---|---|---|
| H-01 Verificar el rol del entrenador | El rol viene de la autenticación, que está en la capa de API (otra semana). Agregar un parámetro obligatorio a la función rompería las 15 pruebas originales, que no se pueden modificar | En la API, verificar el rol antes de llamar a la función, con una prueba de abuso (un socio o un recepcionista intenta registrar asistencia y recibe 403) |
| Zona horaria de `ahora` | La API aún no existe; el docstring ya indica que `ahora` va en hora local | Convertir a la hora de Colombia en la API antes de llamar a la función, con una prueba cerca de la medianoche |
| Asistencia repetida el mismo día | El contrato no define qué pasa; no es un defecto del código actual | Decidir la regla en la HU y agregar la prueba |

**Claves expuestas:** Ninguna.
