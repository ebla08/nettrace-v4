import hashlib
import json
import time


def serializar(datos):
    return json.dumps(
        datos,
        sort_keys=True,
        ensure_ascii=False,
        separators=(",", ":")
    )


def sha256(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


class Bloque:

    def __init__(self, indice, datos, hash_previo, dificultad=3):
        self.indice = indice
        self.marca_tiempo = time.time()
        self.datos = datos
        self.hash_previo = hash_previo
        self.dificultad = dificultad
        self.nonce = 0
        self.hash = self.calcular_hash()

    def contenido(self):
        return {
            "indice": self.indice,
            "marca_tiempo": self.marca_tiempo,
            "datos": self.datos,
            "hash_previo": self.hash_previo,
            "dificultad": self.dificultad,
            "nonce": self.nonce
        }

    def calcular_hash(self):
        return sha256(serializar(self.contenido()))
