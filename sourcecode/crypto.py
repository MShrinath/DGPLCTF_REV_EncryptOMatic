import base64
from utils import _jk

def _mc(c, k, i):
    return chr(((ord(c) ^ (k + i)) + i * k) % 127)

def deathtrap(data, key):
    enc = ''
    for i, c in enumerate(data):
        mc = _mc(c, key, i)
        enc += mc
    b64 = base64.b64encode(enc.encode()).decode()
    flg = _jk(5) + b64[::-1] + _jk(3)
    return flg[::-1]
