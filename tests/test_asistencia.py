from datetime import date, datetime

import pytest

from fitbarrio.asistencia import (
    Asistencia,
    Membresia,
    MembresiaVencida,
    SocioNoExiste,
    registrar_asistencia,
)

AHORA = datetime(2026, 11, 7, 18, 0)
SOCIOS = {12: "Ana Ruiz", 13: "Luis Pérez"}


def membresia(socio_id=12, inicio=date(2026, 11, 1), fin=date(2026, 11, 30), estado="activa"):
    return Membresia(socio_id, inicio, fin, estado)


# --- Casos normales ---

def test_socio_con_membresia_vigente_registra_asistencia():
    resultado = registrar_asistencia(12, SOCIOS, [membresia()], AHORA)
    assert resultado == Asistencia(socio_id=12, fecha_hora=AHORA)


def test_con_varias_membresias_basta_una_vigente():
    vencida = membresia(inicio=date(2026, 9, 1), fin=date(2026, 9, 30))
    vigente = membresia()
    resultado = registrar_asistencia(12, SOCIOS, [vencida, vigente], AHORA)
    assert resultado.socio_id == 12


def test_ignora_las_membresias_de_otros_socios():
    otra_persona = membresia(socio_id=13)
    with pytest.raises(MembresiaVencida):
        registrar_asistencia(12, SOCIOS, [otra_persona], AHORA)


# --- Casos límite ---

def test_ultimo_dia_de_la_membresia_si_puede_entrar():
    m = membresia(fin=date(2026, 11, 7))
    assert registrar_asistencia(12, SOCIOS, [m], AHORA).socio_id == 12


def test_primer_dia_de_la_membresia_si_puede_entrar():
    m = membresia(inicio=date(2026, 11, 7))
    assert registrar_asistencia(12, SOCIOS, [m], AHORA).socio_id == 12


def test_un_dia_despues_del_vencimiento_se_rechaza():
    m = membresia(fin=date(2026, 11, 6))
    with pytest.raises(MembresiaVencida):
        registrar_asistencia(12, SOCIOS, [m], AHORA)


def test_socio_sin_membresias_se_rechaza():
    with pytest.raises(MembresiaVencida):
        registrar_asistencia(12, SOCIOS, [], AHORA)


# --- Casos de error ---

def test_socio_que_no_existe():
    with pytest.raises(SocioNoExiste):
        registrar_asistencia(99, SOCIOS, [membresia(socio_id=99)], AHORA)


@pytest.mark.parametrize("socio_id", [0, -5, "12", None, 1.5, True])
def test_socio_id_invalido(socio_id):
    with pytest.raises(ValueError):
        registrar_asistencia(socio_id, SOCIOS, [membresia()], AHORA)


def test_membresia_no_activa_se_rechaza():
    m = membresia(estado="suspendida")
    with pytest.raises(MembresiaVencida):
        registrar_asistencia(12, SOCIOS, [m], AHORA)


# --- Pruebas de la revisión de la semana 6 (H-02 y abuso de vigencia) ---

@pytest.mark.parametrize("ahora", [date(2026, 11, 7), "2026-11-07 18:00", None])
def test_ahora_que_no_es_datetime_se_rechaza(ahora):
    with pytest.raises(ValueError):
        registrar_asistencia(12, SOCIOS, [membresia()], ahora)


def test_membresia_que_aun_no_empieza_se_rechaza():
    m = membresia(inicio=date(2026, 11, 8))
    with pytest.raises(MembresiaVencida):
        registrar_asistencia(12, SOCIOS, [m], AHORA)
