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


ESTADO_ACTIVA = "activa"


def _es_entero_positivo(valor):
    # bool es subclase de int en Python, por eso se excluye aparte.
    return isinstance(valor, int) and not isinstance(valor, bool) and valor > 0


def _esta_vigente(membresia, dia):
    return membresia.estado == ESTADO_ACTIVA and membresia.fecha_inicio <= dia <= membresia.fecha_fin


def registrar_asistencia(socio_id, socios, membresias, ahora):
    if not _es_entero_positivo(socio_id):
        raise ValueError("socio_id debe ser un entero positivo")
    if socio_id not in socios:
        raise SocioNoExiste(f"El socio {socio_id} no existe")

    hoy = ahora.date()
    tiene_vigente = any(
        m.socio_id == socio_id and _esta_vigente(m, hoy) for m in membresias
    )
    if not tiene_vigente:
        raise MembresiaVencida(f"El socio {socio_id} no tiene membresía vigente")

    return Asistencia(socio_id=socio_id, fecha_hora=ahora)
