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
    raise NotImplementedError
