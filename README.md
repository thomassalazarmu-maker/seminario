# FitBarrio

Sistema de gestión para un gimnasio de barrio (membresías, pagos, asistencia y reservas).
Proyecto final del seminario *Inteligencia Artificial Aplicada al Ciclo de Vida del Software*.

Estudiante: Thomas Salazar Murcia

## Funcionalidad de la semana 5

### Historia de usuario

**HU-04. Registrar asistencia.** Como entrenador, quiero registrar la asistencia de un socio
con pocos clics, para saber quién entra al gimnasio y evitar que entren socios con la membresía vencida.

**Criterio de aceptación:**
- Dado un socio con una membresía vigente, cuando el entrenador registra su asistencia, entonces se guarda la asistencia con la fecha y hora de ingreso.
- Dado un socio con la membresía vencida (o sin membresía), cuando se intenta registrar la asistencia, entonces el sistema la rechaza con el error «membresía vencida» (en la API corresponde al código 403).
- Dado un socio que no existe, cuando se intenta registrar la asistencia, entonces el sistema responde con el error «socio no existe» (en la API corresponde al código 404).

### Contrato de la función

Archivo: `fitbarrio/asistencia.py`

```python
def registrar_asistencia(
    socio_id: int,
    socios: dict[int, str],
    membresias: list[Membresia],
    ahora: datetime,
) -> Asistencia
```

**Qué recibe**
- `socio_id`: entero positivo con el id del socio.
- `socios`: diccionario `{id: nombre}` con los socios registrados.
- `membresias`: lista de `Membresia(socio_id, fecha_inicio, fecha_fin, estado)`.
- `ahora`: fecha y hora del ingreso. Se recibe como parámetro (no se llama a `datetime.now()` dentro) para poder probar la función con fechas fijas.

**Qué devuelve**
- `Asistencia(socio_id, fecha_hora)` con `fecha_hora == ahora`.

**Qué errores lanza**
- `ValueError` si `socio_id` no es un entero positivo (los booleanos tampoco valen).
- `SocioNoExiste` si `socio_id` no está en `socios`.
- `MembresiaVencida` si el socio no tiene ninguna membresía vigente.

**Supuestos**
- Una membresía está vigente si su estado es `"activa"` y `fecha_inicio <= ahora.date() <= fecha_fin`. Los dos extremos cuentan: el socio puede entrar el primer y el último día.
- Si el socio tiene varias membresías, basta con que una esté vigente.
- La función no guarda nada en base de datos: solo valida y devuelve la asistencia. Guardarla es trabajo de la capa de la API.

**Casos límite**
- Ingreso el último día de la membresía (`fecha_fin == hoy`): se permite.
- Ingreso el primer día (`fecha_inicio == hoy`): se permite.
- Ingreso un día después de `fecha_fin`: se rechaza.
- Socio sin membresías: se rechaza.

**Ejemplos**

| Entrada | Salida |
|---|---|
| `socio_id=12`, membresía activa del 2026-11-01 al 2026-11-30, `ahora=2026-11-07 18:00` | `Asistencia(socio_id=12, fecha_hora=2026-11-07 18:00)` |
| `socio_id=12`, membresía activa hasta 2026-11-06, `ahora=2026-11-07 18:00` | lanza `MembresiaVencida` |
| `socio_id=99` que no está en `socios` | lanza `SocioNoExiste` |
| `socio_id=0` | lanza `ValueError` |

### Cómo ejecutar las pruebas

```bash
pip install -r requirements.txt
pytest
```

Si `pytest` no se reconoce como comando (pasa en Windows), usa `python -m pytest`.

## Uso de IA

El registro de las sugerencias del asistente está en [`bitacora_ia.md`](bitacora_ia.md).
