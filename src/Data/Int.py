# pypurs: raw
import math
import re

_DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"


def _i32(x):
    return ((x + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def fromNumberImpl(just):
    def _g1(nothing):
        def _g2(n):
            if isinstance(n, bool) or not math.isfinite(n):
                return nothing
            if n == int(n) and -2147483648 <= n <= 2147483647:
                return just(int(n))
            return nothing

        return _g2

    return _g1


def toNumber(n):
    return float(n)


def fromStringAsImpl(just):
    def _g1(nothing):
        def _g2(radix):
            if radix < 11:
                digits = f"[0-{radix - 1}]"
            elif radix == 11:
                digits = "[0-9a]"
            else:
                digits = f"[0-9a-{chr(86 + radix)}]"
            pattern = re.compile(rf"^[\+\-]?{digits}+$", re.IGNORECASE)

            def _g3(s):
                if pattern.match(s):
                    i = int(s, radix)
                    if -2147483648 <= i <= 2147483647:
                        return just(i)
                return nothing

            return _g3

        return _g2

    return _g1


def toStringAs(radix):
    def _g(i):
        if i == 0:
            return "0"
        neg = i < 0
        n = -i if neg else i
        chars = []
        while n > 0:
            n, r = divmod(n, radix)
            chars.append(_DIGITS[r])
        if neg:
            chars.append("-")
        chars.reverse()
        return "".join(chars)

    return _g


def quot(x):
    def _g(y):
        if y == 0:
            return 0
        q = abs(x) // abs(y)
        if (x < 0) ^ (y < 0):
            q = -q
        return _i32(q)

    return _g


def rem(x):
    def _g(y):
        if y == 0:
            return 0
        q = abs(x) // abs(y)
        if (x < 0) ^ (y < 0):
            q = -q
        return _i32(x - q * y)

    return _g


def pow(x):
    def _g(y):
        if y < 0:
            if x == 1:
                return 1
            if x == -1:
                return 1 if (y % 2 == 0) else -1
            return 0
        if y == 0:
            return 1
        return _i32(__builtins__["pow"](x & 0xFFFFFFFF, y, 0x100000000))

    return _g
