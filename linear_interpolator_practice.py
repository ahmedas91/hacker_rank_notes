"""
Linear interpolator: a practice problem

You get two lists of the same length, `xs` and `ys`. Together they are points
on a graph, called knots: the first knot is (xs[0], ys[0]), and so on. There
are at least two knots, their x values are all different, and they can come
in any order.

Join neighbouring knots with straight lines. Write interpolate(xs, ys, x)
so that it returns the height of that joined-up line at `x`.

If `x` is left of the first knot or right of the last knot, keep the nearest
end line going straight.

Example
    xs = [1, 3, 6]
    ys = [10, 20, 5]

    interpolate(xs, ys, 2) returns 15.0   half-way between (1, 10) and (3, 20)
    interpolate(xs, ys, 3) returns 20.0   exactly on a knot
    interpolate(xs, ys, 7) returns 0.0    past the last knot: the last line
                                          drops 5 per step, so one step past
                                          (6, 5) gives 0
    interpolate(xs, ys, 0) returns 5.0    before the first knot: the first
                                          line rises 5 per step, so one step
                                          back from (1, 10) gives 5

How to use this file
    Write your code inside interpolate, then run the file.
    It checks your answer on 16 small tests and 1 big one.
    An answer counts as right if it is within 0.000001 of the expected value.
"""


def interpolate(xs, ys, x):
    # Idea:
    # Speed:
    # Edge cases:
    return None


# ---------------------------------------------------------------------------
# Tests. You do not need to read or change anything below this line.
# ---------------------------------------------------------------------------

SMALL_TESTS = [
    ('Example: between two knots', [1, 3, 6], [10, 20, 5], 2, 15.0),
    ('Example: exactly on a middle knot', [1, 3, 6], [10, 20, 5], 3, 20.0),
    ('Example: right of the last knot', [1, 3, 6], [10, 20, 5], 7, 0.0),
    ('Example: left of the first knot', [1, 3, 6], [10, 20, 5], 0, 5.0),
    ('Exactly on the first knot', [1, 3, 6], [10, 20, 5], 1, 10.0),
    ('Exactly on the last knot', [1, 3, 6], [10, 20, 5], 6, 5.0),
    ('Knots given out of order, x inside', [6, 1, 3], [5, 10, 20], 4.5, 12.5),
    ('Knots given out of order, x outside', [6, 1, 3], [5, 10, 20], -2, -5.0),
    ('Only two knots, x between them', [0, 10], [0, 5], 4, 2.0),
    ('Only two knots, x left of both', [10, 0], [5, 0], -2, -1.0),
    ('Only two knots, x right of both', [0, 10], [0, 5], 12, 6.0),
    ('Negative and decimal numbers', [-2.5, 0, 4], [1.5, -1, 3], -1, 0.0),
    ('Decimal answer that is not a whole number', [0, 3], [0, 1], 2, 0.6666666666666666),
    ('A flat stretch', [1, 2, 5, 9], [4, 7, 7, 1], 3.5, 7.0),
    ('Far outside the knots', [1, 2, 4], [1, 4, 5], 1000, 503.0),
    ('Many knots out of order', [8, 2, 14, 5, 11, -1], [3, 9, -4, 0, 6, 2], 9.25, 4.25),
]


def _big_knots():
    # Builds the same 200,000 knots on every computer, in a shuffled order.
    state = [20261205]

    def nxt(limit):
        state[0] = (state[0] * 1103515245 + 12345) % 2147483648
        return (state[0] >> 8) % limit

    n = 200000
    xs = [3 * k + nxt(3) for k in range(n)]
    ys = [nxt(2001) - 1000 for _ in range(n)]
    order = list(range(n))
    for k in range(n - 1, 0, -1):
        r = nxt(k + 1)
        order[k], order[r] = order[r], order[k]
    return [xs[i] for i in order], [ys[i] for i in order]


BIG_QUERIES = [370368.5, -10, 600022]
BIG_EXPECTED = [-923.4, -793.0, 12.333333333333334]


def _close(answer, expected):
    if isinstance(answer, bool) or not isinstance(answer, (int, float)):
        return False
    return abs(answer - expected) <= 0.000001 * max(1.0, abs(expected))


def _run_tests():
    import time

    passed = 0
    for number, (name, xs, ys, x, expected) in enumerate(SMALL_TESTS, start=1):
        try:
            answer = interpolate(list(xs), list(ys), x)
        except Exception as error:
            print("Test %d FAILED (%s): your code stopped with %s: %s" % (number, name, type(error).__name__, error))
            continue
        if _close(answer, expected):
            passed += 1
            print("Test %d passed (%s)" % (number, name))
        else:
            print("Test %d FAILED (%s)" % (number, name))
            print("    xs = %r, ys = %r, x = %r" % (xs, ys, x))
            print("    your answer = %r" % (answer,))
            print("    expected    = %r" % (expected,))

    number = len(SMALL_TESTS) + 1
    print("Test %d: 200,000 knots in a shuffled order, asked three times. A fast solution takes about a second." % number)
    big_xs, big_ys = _big_knots()
    start = time.time()
    try:
        answers = [interpolate(list(big_xs), list(big_ys), q) for q in BIG_QUERIES]
        seconds = time.time() - start
        ok = all(_close(a, e) for a, e in zip(answers, BIG_EXPECTED))
        if ok and seconds <= 10:
            passed += 1
            print("Test %d passed in %.2f seconds" % (number, seconds))
        elif ok:
            print("Test %d: right answers, but it took %.1f seconds, which a real test would not allow" % (number, seconds))
        else:
            print("Test %d FAILED" % number)
            for q, a, e in zip(BIG_QUERIES, answers, BIG_EXPECTED):
                print("    x = %r: your answer = %r, expected = %r" % (q, a, e))
    except Exception as error:
        print("Test %d FAILED: your code stopped with %s: %s" % (number, type(error).__name__, error))

    print()
    print("%d of %d tests passed" % (passed, number))


if __name__ == "__main__":
    _run_tests()
