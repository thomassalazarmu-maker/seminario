"""HU-04. Registrar asistencia de un socio."""
from dataclasses import dataclass
from datetime import date, datetime


class SocioNoExiste(Exception):
    """El id de socio no está en el diccionario de socios (404 en la API)."""


class MembresiaVencida(Exception):
    """El socio no tiene ninguna membresía vigente (403 en la API)."""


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
    """Dice si valor es un int mayor que 0. Los bool no cuentan."""
    # bool es subclase de int en Python, por eso se excluye aparte.
    return isinstance(valor, int) and not isinstance(valor, bool) and valor > 0


def _esta_vigente(membresia, dia):
    """Dice si la membresía está activa y dia cae entre inicio y fin (ambos incluidos)."""
    return (
        membresia.estado == ESTADO_ACTIVA
        and membresia.fecha_inicio <= dia <= membresia.fecha_fin
    )


def registrar_asistencia(socio_id, socios, membresias, ahora):
    """Registra el ingreso de un socio si tiene una membresía vigente.

    No guarda nada en base de datos: solo valida y devuelve la asistencia.

    Args:
        socio_id: entero positivo con el id del socio (los booleanos no valen).
        socios: diccionario {id: nombre} con los socios registrados.
        membresias: lista de Membresia.
        ahora: datetime del ingreso, en la hora local del gimnasio. La fecha
            de vigencia se toma de ahora.date(), así que no debe llegar
            convertida a otra zona horaria.

    Returns:
        Asistencia(socio_id, fecha_hora) con fecha_hora igual a ahora.

    Raises:
        ValueError: si socio_id no es un entero positivo o si ahora no es
            un datetime.
        SocioNoExiste: si socio_id no está en socios.
        MembresiaVencida: si el socio no tiene ninguna membresía vigente.
    """
    if not _es_entero_positivo(socio_id):
        raise ValueError("socio_id debe ser un entero positivo")
    if not isinstance(ahora, datetime):
        raise ValueError("ahora debe ser un datetime")
    if socio_id not in socios:
        raise SocioNoExiste(f"El socio {socio_id} no existe")

    hoy = ahora.date()
    tiene_vigente = any(
        m.socio_id == socio_id and _esta_vigente(m, hoy) for m in membresias
    )
    if not tiene_vigente:
        raise MembresiaVencida(f"El socio {socio_id} no tiene membresía vigente")

    return Asistencia(socio_id=socio_id, fecha_hora=ahora)
