from src.bloque import Bloque, serializar, sha256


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

def test_creacion_bloque():
    datos = {"equipo": "SW-01", "vlan": 20}
    bloque = Bloque(1, datos, "0" * 64)

    assert bloque.indice == 1
    assert bloque.datos == datos
    assert bloque.nonce == 0
    assert bloque.dificultad == 3


def test_hash_bloque():
    bloque = Bloque(1, {"vlan": 20}, "0" * 64)

    assert bloque.hash == bloque.calcular_hash()
    assert len(bloque.hash) == 64


def test_manipulacion_bloque():
    bloque = Bloque(1, {"vlan": 20}, "0" * 64)

    bloque.datos["vlan"] = 99

    assert bloque.hash != bloque.calcular_hash()

