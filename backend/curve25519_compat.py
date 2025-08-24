from nacl.public import PrivateKey, PublicKey
from nacl.bindings import crypto_scalarmult

class Private:
    def __init__(self, key=None):
        self._sk = PrivateKey.generate() if key is None else PrivateKey(key)
    def get_public(self):
        return Public(self._sk.public_key)
    def get_shared_key(self, pub, transform=lambda x: x):
        ss = crypto_scalarmult(self._sk.encode(), pub._pk.encode())
        return transform(ss)
    def serialize(self):
        return bytes(self._sk)

class Public:
    def __init__(self, pk_bytes):
        self._pk = pk_bytes if isinstance(pk_bytes, PublicKey) else PublicKey(pk_bytes)
    def serialize(self):
        return bytes(self._pk)
