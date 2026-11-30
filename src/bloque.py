import hashlib
import json


def serializar(datos):
    return json.dumps(
        datos,
        sort_keys=True,
        ensure_ascii=False,
        separators=(",", ":")
    )


def sha256(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()
