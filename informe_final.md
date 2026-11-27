# Informe final del proyecto integrador

**Proyecto:** FitBarrio, gestión de un gimnasio de barrio
**Estudiante:** Thomas Salazar Murcia
**Repositorio:** [thomassalazarmu-maker/seminario](https://github.com/thomassalazarmu-maker/seminario)
**Fecha:** 2026-11-27

> **Alcance de la evidencia.** Este informe se contrastó con el contenido de la rama `main`. El repositorio contiene el código de HU-04, sus pruebas, la bitácora, la revisión de seguridad y el workflow de CI. No contiene la propuesta del módulo 1, la entrevista, el documento de requisitos, el diseño/ADR ni una guía de despliegue. Por eso se identifican como contexto aportado por el estudiante, pero no se presentan como artefactos verificados. El código publicado tampoco implementa todavía la aplicación web descrita como visión del proyecto.

## 1. Resumen

FitBarrio aborda el registro de asistencia de socios de un gimnasio de barrio. La visión del proyecto incluye gestionar membresías, pagos, asistencia y reservas; sin embargo, el repositorio implementa por ahora una sola funcionalidad: la HU-04, registrar asistencia.
La entrega actual es una librería Python, no una aplicación web desplegable: no contiene frontend, API Flask ni conexión a PostgreSQL.
Usé Claude en modo chat para apoyar el contrato de la función, proponer pruebas y refactorizar; también registré una revisión de código y seguridad.
La bitácora documenta ocho entradas y varias decisiones aceptadas, modificadas o rechazadas.
La suite tiene 19 casos de prueba y la ejecución de GitHub Actions terminó correctamente en Python 3.10 y 3.14.
El workflow ejecuta pytest y Ruff; no calcula cobertura ni ejecuta pip-audit. La revisión de seguridad sí documenta un resultado de pip-audit sin vulnerabilidades conocidas.

## 2. Problema y usuario

El escenario descrito para FitBarrio es un gimnasio de barrio con una sede, aproximadamente 150 socios y tres usuarios internos: la dueña y dos entrenadores. Según la descripción del proyecto, el registro de membresías, pagos, asistencia y reservas se hacía en un cuaderno y por WhatsApp. Estos datos se presentan como el contexto del caso; la propuesta del módulo 1 y la entrevista del módulo 2 no están incluidas en el repositorio, así que no puedo enlazarlas ni verificarlas desde allí.

La necesidad implementada es que un entrenador pueda registrar la asistencia de un socio y que el sistema no permita el ingreso si el socio no existe o no tiene una membresía vigente. El README define esos criterios y el contrato de `registrar_asistencia`. La función recibe el identificador, un diccionario de socios, una lista de membresías y la fecha/hora; devuelve una `Asistencia` o lanza una excepción de validación.

El README menciona códigos HTTP 403 y 404 como correspondencia para una futura capa de API. La función actual no es una API y no genera respuestas HTTP: la capa web y el almacenamiento quedan fuera de esta entrega.

## 3. La IA en el ciclo de vida

La herramienta registrada en la bitácora es Claude (Anthropic), en modo chat. Para las fases cuyos documentos no están en el repositorio, indico la afirmación del borrador y la evidencia que falta en vez de inventar enlaces.

| Fase | Qué se hizo con IA | Evidencia disponible | Cómo se verificó |
|---|---|---|---|
| Fundamentos | El borrador informa una evaluación de diez prompts. | El banco de prompts no está en el repositorio. | No se puede verificar allí la ejecución ni la calificación de esos prompts. |
| Requisitos | El borrador describe el caso del gimnasio, requisitos no funcionales y siete historias. | No está incluido el documento de requisitos, la propuesta ni la entrevista. El README sí explica el criterio de aceptación de HU-04. | Se pueden comprobar los criterios de HU-04 contra el contrato y sus pruebas; no las otras historias. |
| Diseño | El borrador menciona alternativas, una matriz ponderada y ADR-001. | No se encontró el documento de diseño ni el ADR en la rama `main`. | La bitácora registra que se rechazó mezclar PostgreSQL con la regla de negocio; no basta para verificar la matriz o los diagramas. |
| Código | Claude sugirió HU-04, el parámetro `ahora`, una implementación inicial y un refactor. | [Bitácora](https://github.com/thomassalazarmu-maker/seminario/blob/main/bitacora_ia.md), [código](https://github.com/thomassalazarmu-maker/seminario/blob/main/fitbarrio/asistencia.py), commits [75a0bd5](https://github.com/thomassalazarmu-maker/seminario/commit/75a0bd50af9cf7f83a5c1f0719a10e459852a653) y [f94691b](https://github.com/thomassalazarmu-maker/seminario/commit/f94691bc9f53f074e3d6cdc9643d557add516e7a). | Revisé el contrato, comparé el refactor con las pruebas y mantuve la regla de negocio independiente de una base de datos. |
| Pruebas | Se escribieron pruebas para casos normales, límites y errores; luego se agregaron pruebas tras la revisión. | [Pruebas](https://github.com/thomassalazarmu-maker/seminario/blob/main/tests/test_asistencia.py), [commit de pruebas](https://github.com/thomassalazarmu-maker/seminario/commit/5fef4f692d38b9b62dce65adf018a5f3bd63c3a9). | En la ejecución actual se recogen 19 casos; todos pasan. |
| Revisión y operación | Claude apoyó una revisión de seguridad. Se añadió CI para ejecutar pruebas y Ruff. | [Revisión de seguridad](https://github.com/thomassalazarmu-maker/seminario/blob/main/revision_seguridad.md), [workflow](https://github.com/thomassalazarmu-maker/seminario/blob/main/.github/workflows/ci.yml), [ejecución de CI](https://github.com/thomassalazarmu-maker/seminario/actions/runs/46070380618). | Leí los hallazgos, comprobé los cambios y verifiqué que ambos trabajos de CI terminaron en verde. No hay guía de despliegue ni plan de operación en el repositorio. |

El uso de IA registrado está en las ocho entradas de la [bitácora](https://github.com/thomassalazarmu-maker/seminario/blob/main/bitacora_ia.md). Para completar la evidencia de clase, se deben agregar al repositorio los documentos de requisitos, diseño/ADR, propuesta, entrevista y operación si se van a citar en la entrega.

## 4. Verificación: lo que la IA hizo mal y cómo lo encontré

### Caso 1: `True` aceptado como identificador de socio

- **Fase:** implementación y pruebas.
- **Qué propuso la IA:** validar el identificador con `isinstance(socio_id, int)`.
- **Qué estaba mal:** en Python, `bool` es una subclase de `int`; por eso `True` podía pasar como identificador.
- **Cómo lo detecté:** la prueba parametrizada `test_socio_id_invalido` incluye `True`; la bitácora registra que la versión inicial falló en ese caso.
- **Qué hice:** excluí explícitamente los booleanos en `_es_entero_positivo`. La corrección está en el [commit 75a0bd5](https://github.com/thomassalazarmu-maker/seminario/commit/75a0bd50af9cf7f83a5c1f0719a10e459852a653) y la prueba permanece en [test_asistencia.py](https://github.com/thomassalazarmu-maker/seminario/blob/main/tests/test_asistencia.py).

### Caso 2: parámetro `ahora` sin validar

- **Fase:** revisión de código y seguridad.
- **Qué propuso la IA:** la función recibía `ahora` y llamaba `.date()` sin comprobar su tipo.
- **Qué estaba mal:** un `date`, texto u otro valor podía producir `AttributeError`, aunque el contrato requiere un `datetime`.
- **Cómo lo detecté:** la revisión reprodujo el error con una fecha y con texto; la bitácora documenta la comprobación.
- **Qué hice:** añadí validación que lanza `ValueError` y casos de prueba para entradas inválidas, además de una prueba de membresía que aún no empieza. Está corregido en el [commit a3af5af](https://github.com/thomassalazarmu-maker/seminario/commit/a3af5afefb6d424f87a488fa6475098fcaf93d1e).

### Caso 3: dependencia de pruebas sin versión fijada

- **Fase:** revisión de dependencias.
- **Qué estaba mal:** en el commit revisado, `requirements.txt` permitía instalar distintas versiones de pytest, haciendo menos reproducible el entorno.
- **Cómo lo detecté:** se comparó el manifiesto con el criterio de fijación de versiones de la revisión.
- **Qué hice:** la versión actual está fijada como `pytest==9.2.0`; el cambio se registra en el [commit a3af5af](https://github.com/thomassalazarmu-maker/seminario/commit/a3af5afefb6d424f87a488fa6475098fcaf93d1e).

### Decisión de diseño: no conectar la función directamente a PostgreSQL

La bitácora también registra que Claude propuso que la función accediera a PostgreSQL mediante Flask/SQLAlchemy. Rechacé esa sugerencia para mantener la regla de negocio aislada del almacenamiento y poder probarla en memoria. Esto es una decisión de diseño registrada, no una funcionalidad que se haya implementado.

El borrador menciona además un error de `float` para dinero y un diseño de autenticación sin login. No encontré en la rama actual el banco de prompts, el documento de diseño ni los commits que permitan verificar esos dos casos; por ello no los presento aquí como hallazgos comprobados del repositorio.

## 5. Estado final del sistema

- **Arquitectura implementada:** paquete Python con una función de negocio y dataclasses. El README indica que por ahora es una librería sin programa principal. No hay frontend, endpoints Flask ni persistencia PostgreSQL implementados en esta rama.
- **Funcionalidad terminada:** HU-04, registrar asistencia cuando el socio existe y tiene una membresía activa dentro de sus fechas. Las demás historias mencionadas en el borrador no están implementadas ni descritas en los archivos disponibles del repositorio.
- **Pruebas:** pytest recoge 19 casos y pasan. Ruff se ejecuta en el pipeline con las reglas configuradas en `pyproject.toml`. El [workflow de CI](https://github.com/thomassalazarmu-maker/seminario/blob/main/.github/workflows/ci.yml) corre en Python 3.10 y 3.14; la [ejecución #1](https://github.com/thomassalazarmu-maker/seminario/actions/runs/46070380618) terminó correctamente en ambas versiones.
- **Cobertura:** el borrador informa 100 % (31 de 31 líneas) para `asistencia.py`, pero el repositorio no incluye un reporte de cobertura y el workflow no la calcula. Para presentar ese porcentaje como verificado, se debe adjuntar el reporte o añadir la medición al pipeline.
- **Dependencias y auditoría:** `requirements.txt` fija `pytest==9.2.0`. `revision_seguridad.md` registra que pip-audit no encontró vulnerabilidades conocidas, pero el workflow actual no ejecuta pip-audit.
- **Compatibilidad:** el README declara Python 3.9 o superior, pero CI prueba 3.10 y 3.14. Como pytest 9.2 requiere Python 3.10 o superior, la configuración actual no valida la instalación de dependencias en Python 3.9.
- **Pendientes:** H-01, verificar en la futura capa de API que quien registra sea entrenador; el hallazgo H-02 está corregido y H-03 está resuelto con la versión fijada. La revisión también deja por decidir el manejo de zonas horarias y asistencias repetidas el mismo día. Las demás historias y la aplicación web siguen fuera del alcance implementado.

La revisión de seguridad completa está en [revision_seguridad.md](https://github.com/thomassalazarmu-maker/seminario/blob/main/revision_seguridad.md). Allí se documentan seis hallazgos: H-01 pendiente; H-02 corregido; H-03 corregido; y H-04 a H-06 corregidos.

## 6. Reflexión ética y legal

| Principio | Decisión en este proyecto | Evidencia |
|---|---|---|
| Datos personales (Ley 1581 de 2012) | La versión del repositorio no almacena datos personales en una base de datos. Los ejemplos de código y pruebas son datos de demostración. Esto no demuestra cumplimiento legal de una aplicación desplegada. | [Código](https://github.com/thomassalazarmu-maker/seminario/tree/main/fitbarrio), [`.env.example`](https://github.com/thomassalazarmu-maker/seminario/blob/main/.env.example) |
| Sesgo | La decisión de acceso de HU-04 depende de reglas explícitas: socio existente, membresía activa y fechas inclusivas. No hay un modelo de IA en tiempo de ejecución. | [Contrato y código](https://github.com/thomassalazarmu-maker/seminario/blob/main/fitbarrio/asistencia.py) |
| Transparencia | El uso de Claude y las decisiones aceptadas, modificadas o rechazadas están descritos en la bitácora. | [Bitácora](https://github.com/thomassalazarmu-maker/seminario/blob/main/bitacora_ia.md) |
| Responsabilidad | Revisé el código y las pruebas; rechacé acoplar la regla de negocio a la base de datos y atendí los errores detectados por las pruebas y la revisión. | [Pruebas](https://github.com/thomassalazarmu-maker/seminario/blob/main/tests/test_asistencia.py), [revisión](https://github.com/thomassalazarmu-maker/seminario/blob/main/revision_seguridad.md) |
| Propiedad intelectual y licencia | El README declara «Uso académico, sin licencia». La herramienta de IA registrada fue Claude en modo chat. La autoría y condiciones de uso del código generado deben quedar claras antes de distribuir el sistema. | [README](https://github.com/thomassalazarmu-maker/seminario/blob/main/README.md), [bitácora](https://github.com/thomassalazarmu-maker/seminario/blob/main/bitacora_ia.md) |

El principal dilema fue equilibrar rapidez de desarrollo con privacidad y separación de responsabilidades. Como el sistema aún no tiene almacenamiento ni autenticación, mantuve los datos de ejemplo y evité incorporar información real o una conexión a la base de datos en la función. Antes de desplegar una aplicación para el gimnasio, habría que definir quién accede a los datos, cómo se protegen, cómo se informa a socios y entrenadores y cuál es el procedimiento para ejercer sus derechos. Esa protección todavía no puede afirmarse como implementada.

## 7. Aprendizajes

Aprendí a escribir pruebas para casos normales, límites y errores antes de confiar en una implementación generada por IA. La prueba de `True` como identificador mostró que una respuesta aparentemente correcta puede fallar en un detalle propio del lenguaje. También aprendí a revisar los tipos de entrada, a mantener la regla de negocio independiente de la base de datos y a tratar la revisión de seguridad como una fuente de hipótesis que debo comprobar. En un proyecto futuro empezaría antes, mantendría la bitácora durante el trabajo y enlazaría desde el principio los documentos de requisitos, diseño y operación con el repositorio.

## 8. Anexos y evidencia

- [Repositorio en GitHub](https://github.com/thomassalazarmu-maker/seminario)
- [Bitácora de uso de IA](https://github.com/thomassalazarmu-maker/seminario/blob/main/bitacora_ia.md)
- [Revisión de código y seguridad](https://github.com/thomassalazarmu-maker/seminario/blob/main/revision_seguridad.md)
- [Código de HU-04](https://github.com/thomassalazarmu-maker/seminario/blob/main/fitbarrio/asistencia.py)
- [Pruebas](https://github.com/thomassalazarmu-maker/seminario/blob/main/tests/test_asistencia.py)
- [Workflow de CI](https://github.com/thomassalazarmu-maker/seminario/blob/main/.github/workflows/ci.yml)
- [Ejecución de CI en verde](https://github.com/thomassalazarmu-maker/seminario/actions/runs/46070380618)

**Documentos no encontrados en el repositorio:** propuesta del módulo 1, entrevista del módulo 2, documento de requisitos, documento de diseño/ADR-001, guía de despliegue, plan de operación y reporte de cobertura. Añádelos o enlázalos antes de entregar si forman parte de la evaluación.
