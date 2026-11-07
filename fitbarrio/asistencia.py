"""HU-04. Registrar asistencia de un socio."""
from dataclasses import dataclass
from datetime import date, datetime


class SocioNoExiste(Exception):
    pass


class MembresiaVencida(Exception):
    pass


@dataclass(frozen=True)
class Membresia:
    socio_id: int
    fecha_inicio: date
    fecha_fin: date
    estado: str


@dataclass(frozen=True)
class Asistencia:
    socio_id: int
    fecha_hora: datetime


def registrar_asistencia(socio_id, socios, membresias, ahora):
    if isinstance(socio_id, bool) or not isinstance(socio_id, int) or socio_id <= 0:
        raise ValueError("socio_id debe ser un entero positivo")
    if socio_id not in socios:
        raise SocioNoExiste(f"El socio {socio_id} no existe")

    hoy = ahora.date()
    vigente = False
    for m in membresias:
        if m.socio_id == socio_id and m.estado == "activa" and m.fecha_inicio <= hoy <= m.fecha_fin:
            vigente = True
    if not vigente:
        raise MembresiaVencida(f"El socio {socio_id} no tiene membresía vigente")

    return Asistencia(socio_id=socio_id, fecha_hora=ahora)
