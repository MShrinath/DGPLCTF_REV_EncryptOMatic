import random

def _f1():
    return ''.join(chr(ord('a') + i) for i in range(26))

def _f2():
    return ''.join(chr(ord('A') + i) for i in range(26))

def _f3():
    return ''.join(chr(ord('0') + i) for i in range(10))

def _jk(length):
    return ''.join(random.choice(_f1() + _f2() + _f3()) for _ in range(length))
