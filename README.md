# FitBarrio

## 1. Qué es

Sistema de gestión para un gimnasio de barrio (membresías, pagos, asistencia y reservas). Proyecto final del seminario *Inteligencia Artificial Aplicada al Ciclo de Vida del Software*.

Hasta ahora está implementada la **HU-04. Registrar asistencia**: como entrenador, quiero registrar la asistencia de un socio con pocos clics, para saber quién entra al gimnasio y evitar que entren socios con la membresía vencida.

**Criterios de aceptación**

- Dado un socio con una membresía vigente, cuando el entrenador registra su asistencia, entonces se guarda la asistencia con la fecha y hora de ingreso.
- Dado un socio con la membresía vencida (o sin membresía), cuando se intenta registrar la asistencia, entonces el sistema la rechaza con el error «membresía vencida» (en la API corresponde al código 403).
- Dado un socio que no existe, cuando se intenta registrar la asistencia, entonces el sistema responde con el error «socio no existe» (en la API corresponde al código 404).

### Contrato de la función

Archivo: `fitbarrio/asistencia.py`

```
def registrar_asistencia(socio_id, socios, membresias, ahora) -> Asistencia
```

- **Recibe:** `socio_id` (entero positivo), `socios` (diccionario `{id: nombre}`), `membresias` (lista de `Membresia(socio_id, fecha_inicio, fecha_fin, estado)`) y `ahora` (`datetime` del ingreso, en hora local; se recibe como parámetro para poder probar con fechas fijas).
- **Devuelve:** `Asistencia(socio_id, fecha_hora)` con `fecha_hora == ahora`.
- **Errores:** `ValueError` si `socio_id` no es un entero positivo (los booleanos tampoco valen) o si `ahora` no es un `datetime`; `SocioNoExiste` si el socio no está en `socios`; `MembresiaVencida` si no tiene ninguna membresía vigente.
- **Supuestos:** una membresía está vigente si su estado es `"activa"` y `fecha_inicio <= ahora.date() <= fecha_fin` (los dos extremos cuentan). Con varias membresías basta una vigente. La función no guarda nada en base de datos: eso le corresponde a la capa de la API.

## 2. Requisitos

- Python 3.9 o superior
- pip
- Dependencias de `requirements.txt` (solo `pytest`)

## 3. Instalación

```
git clone https://github.com/thomassalazarmu-maker/seminario.git
cd seminario
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux o macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## 4. Ejecución

Por ahora el proyecto es una librería sin programa principal. Ejemplo de uso desde la carpeta raíz:

```python
from datetime import date, datetime
from fitbarrio.asistencia import Membresia, registrar_asistencia

socios = {12: "Ana Ruiz"}
membresias = [Membresia(12, date(2026, 11, 1), date(2026, 11, 30), "activa")]
print(registrar_asistencia(12, socios, membresias, datetime(2026, 11, 7, 18, 0)))
```

## 5. Pruebas

```
pytest
```

Si `pytest` no se reconoce como comando (pasa en Windows), usa `python -m pytest`.

GitHub Actions ejecuta las pruebas y Ruff en Python 3.10 y 3.14 al hacer push o
abrir/actualizar un pull request. También se puede iniciar manualmente desde la
pestaña **Actions** del repositorio.

Análisis estático y de dependencias:

```
pip install ruff pip-audit
ruff check --select E,F,B,S .
pip-audit -r requirements.txt
```

## 6. Estructura

```
fitbarrio/             código de la aplicación (asistencia.py: HU-04)
tests/                 pruebas con pytest
bitacora_ia.md         registro del uso de IA
revision_seguridad.md  informe de revisión de código y seguridad
pyproject.toml         configuración de ruff
requirements.txt       dependencias
.env.example           variables de entorno de ejemplo (por ahora ninguna)
```

## 7. Uso de IA

Claude (Anthropic) se usó para armar el contrato y las pruebas, sugerir el refactor, hacer una segunda revisión de seguridad y redactar borradores de docstrings y README. Cada hallazgo se verificó en el código y cada docstring se comparó con lo que hace la función. El registro está en [`bitacora_ia.md`](bitacora_ia.md) y el resultado de la revisión en [`revision_seguridad.md`](revision_seguridad.md).

## 8. Autor y licencia

Autor: Thomas Salazar Murcia.
Licencia: Uso académico, sin licencia.
