# pypurs: raw
def _i32(x):
    return ((x + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def and_op(n1):
    def _g(n2):
        return _i32(n1 & n2)

    return _g


def or_op(n1):
    def _g(n2):
        return _i32(n1 | n2)

    return _g


globals()["and"] = and_op
globals()["or"] = or_op


def xor(n1):
    def _g(n2):
        return _i32(n1 ^ n2)

    return _g


def shl(n1):
    def _g(n2):
        return _i32((n1 & 0xFFFFFFFF) << (n2 & 31))

    return _g


def shr(n1):
    def _g(n2):
        return _i32(_i32(n1) >> (n2 & 31))

    return _g


def zshr(n1):
    def _g(n2):
        return _i32((n1 & 0xFFFFFFFF) >> (n2 & 31))

    return _g


def complement(n):
    return _i32(~n)
