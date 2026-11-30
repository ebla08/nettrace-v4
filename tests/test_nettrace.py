from src.bloque import serializar, sha256


def test_longitud_hash():
    assert len(sha256("hola")) == 64


def test_serializacion_determinista():
    a = {"equipo": "SW-01", "vlan": 10}
    b = {"vlan": 10, "equipo": "SW-01"}

    assert sha256(serializar(a)) == sha256(serializar(b))


def test_datos_modificados():
    a = {"equipo": "SW-01", "vlan": 10}
    b = {"equipo": "SW-01", "vlan": 20}

    assert sha256(serializar(a)) != sha256(serializar(b))
