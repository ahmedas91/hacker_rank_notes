"""
Share auction: a practice problem

A company is selling `total_shares` shares. Each bid is a list of four numbers:

    [bidder_id, shares_wanted, price, time]

Every bidder places one bid, and no two bids have the same time.

Rules
1. Bids with a higher price are served first.
2. If only one bid has the best remaining price, it gets as many shares as it
   wants, or all the shares that are left if there are not enough.
3. If several bids have the same price, hand out the shares one at a time.
   Go through those bidders in order of time, earliest first, then go round
   again. Skip anyone who already has everything they asked for. Stop when
   they all have what they wanted or the shares run out.
4. Then move down to the next price.

Return the ids of the bidders who got no shares at all, sorted from smallest
to largest.

Example
    bids = [[11, 4, 20, 2], [12, 3, 25, 5], [13, 5, 20, 1], [14, 2, 15, 0], [15, 6, 20, 3]]
    total_shares = 5

    Price 25: bidder 12 is alone. It wants 3 and gets 3. 2 shares are left.
    Price 20: bidders 13, 11 and 15 tie. By time the order is 13, 11, 15.
              13 gets one share, 11 gets one share, and the shares are gone.
    Price 15: bidder 14 gets nothing.

    Answer: [14, 15]

How to use this file
    Write your code inside bidders_with_no_shares, then run the file.
    It checks your answer on 14 small tests and 1 big one.
"""

from itertools import cycle

def bidders_with_no_shares(bids, total_shares):
    # Idea:
    # Speed:
    # Edge cases:

    bidder_id = 0
    shares_wanted = 1
    price = 2
    time = 3

    bids.sort(key=lambda bid: (-bid[price], bid[time] ))

    groups = dict()
    for b in bids:
        groups.setdefault(b[price], []).append(b)

    got = {}
    for b in bids:
        got[b[bidder_id]] = 0

    for price_group in groups:
        group = groups[price_group]

        need = 0
        for b in group:
            need += b[shares_wanted]

        for b in cycle(group):
            if total_shares == 0 or need == 0:
                break
            if b[shares_wanted] > got[b[bidder_id]]:
                need -= 1
                got[b[bidder_id]] += 1
                total_shares -= 1

    return sorted(id for id in got if got[id] == 0)


# ---------------------------------------------------------------------------
# Tests. You do not need to read or change anything below this line.
# ---------------------------------------------------------------------------

SMALL_TESTS = [
    ('Example 1: no two bids share a price',
     [[1, 5, 30, 0], [2, 4, 50, 1], [3, 6, 20, 2]],
     7, [3]),
    ('Example 2: a tie, and the shares run out part-way round',
     [[11, 4, 20, 2], [12, 3, 25, 5], [13, 5, 20, 1], [14, 2, 15, 0], [15, 6, 20, 3]],
     5, [14, 15]),
    ('Example 3: a tie that goes round several times',
     [[11, 4, 20, 2], [12, 3, 25, 5], [13, 5, 20, 1], [14, 2, 15, 0], [15, 6, 20, 3]],
     12, [14]),
    ('No shares to sell',
     [[11, 4, 20, 2], [12, 3, 25, 5], [13, 5, 20, 1], [14, 2, 15, 0], [15, 6, 20, 3]],
     0, [11, 12, 13, 14, 15]),
    ('More shares than anyone wants',
     [[11, 4, 20, 2], [12, 3, 25, 5], [13, 5, 20, 1], [14, 2, 15, 0], [15, 6, 20, 3]],
     100, []),
    ('One bid, enough shares',
     [[7, 3, 10, 0]],
     5, []),
    ('One bid, nothing to sell',
     [[7, 3, 10, 0]],
     0, [7]),
    ('A tie with exactly one share each',
     [[5, 9, 40, 3], [6, 9, 40, 1], [4, 9, 40, 2], [9, 1, 10, 0]],
     3, [9]),
    ('Ids are not in time order',
     [[30, 2, 8, 9], [20, 2, 8, 4], [10, 2, 8, 6], [40, 2, 8, 1]],
     2, [10, 30]),
    ('One tied bidder wants a single share',
     [[1, 1, 12, 0], [2, 5, 12, 1], [3, 5, 12, 2], [4, 4, 7, 3]],
     11, [4]),
    ('Two ties in a row',
     [[1, 2, 9, 5], [2, 2, 9, 3], [3, 4, 6, 1], [4, 4, 6, 0], [5, 4, 6, 2], [6, 1, 2, 7]],
     6, [5, 6]),
    ('The shares end exactly with the top bid',
     [[8, 6, 70, 4], [3, 2, 55, 0], [5, 1, 55, 9]],
     6, [3, 5]),
    ('The best price comes last in the input',
     [[2, 3, 10, 0], [9, 3, 10, 5], [4, 2, 99, 8]],
     4, []),
    ('A mixed case with twelve bids',
     [[151, 4, 8, 24], [148, 7, 5, 33], [125, 3, 13, 43], [176, 3, 8, 44], [122, 2, 3, 34], [129, 8, 8, 5], [131, 7, 3, 39], [117, 5, 3, 31], [197, 7, 5, 12], [111, 6, 3, 26], [132, 8, 5, 47], [193, 8, 3, 37]],
     23, [111, 117, 122, 131, 193]),
]


def _big_bids():
    # Builds the same 1,000 bids on every computer.
    state = [20261204]

    def nxt(limit):
        state[0] = (state[0] * 1103515245 + 12345) % 2147483648
        return (state[0] >> 8) % limit

    n = 1000
    order = list(range(n))
    for k in range(n - 1, 0, -1):
        r = nxt(k + 1)
        order[k], order[r] = order[r], order[k]
    bids = []
    for k in range(n):
        bids.append([k + 1, 1 + nxt(1000000), 10 + nxt(40), order[k]])
    return bids


BIG_TOTAL = 277362219
BIG_EXPECTED = {"count": 419, "sum": 203216, "first": [1, 2, 3, 6, 9], "last": [983, 984, 985, 996, 999]}


def _run_tests():
    import copy
    import threading
    import time

    passed = 0
    for number, (name, bids, total, expected) in enumerate(SMALL_TESTS, start=1):
        try:
            answer = bidders_with_no_shares(copy.deepcopy(bids), total)
        except Exception as error:
            print("Test %d FAILED (%s): your code stopped with %s: %s" % (number, name, type(error).__name__, error))
            continue
        if answer == expected:
            passed += 1
            print("Test %d passed (%s)" % (number, name))
        else:
            print("Test %d FAILED (%s)" % (number, name))
            print("    bids         = %r" % (bids,))
            print("    total_shares = %r" % (total,))
            print("    your answer  = %r" % (answer,))
            print("    expected     = %r" % (expected,))

    number = len(SMALL_TESTS) + 1
    print("Test %d: 1,000 bids and %s shares. A fast solution finishes in well under a second." % (number, format(BIG_TOTAL, ",")))
    warning = threading.Timer(10.0, lambda: print(
        "    Still running after 10 seconds. Handing out shares one at a time is too slow here.\n"
        "    Stop the program and look for a way to settle a whole price level at once."))
    warning.daemon = True
    warning.start()
    start = time.time()
    try:
        answer = bidders_with_no_shares(_big_bids(), BIG_TOTAL)
        seconds = time.time() - start
        ok = (isinstance(answer, list) and len(answer) == BIG_EXPECTED["count"] and sum(answer) == BIG_EXPECTED["sum"]
              and answer[:5] == BIG_EXPECTED["first"] and answer[-5:] == BIG_EXPECTED["last"])
        if ok and seconds <= 10:
            passed += 1
            print("Test %d passed in %.2f seconds" % (number, seconds))
        elif ok:
            print("Test %d: right answer, but it took %.1f seconds, which a real test would not allow" % (number, seconds))
        else:
            count = len(answer) if isinstance(answer, list) else "not a list"
            print("Test %d FAILED: expected %d ids starting %r, and your answer has %s" % (
                number, BIG_EXPECTED["count"], BIG_EXPECTED["first"], count))
    except Exception as error:
        print("Test %d FAILED: your code stopped with %s: %s" % (number, type(error).__name__, error))
    finally:
        warning.cancel()

    print()
    print("%d of %d tests passed" % (passed, number))


if __name__ == "__main__":
    _run_tests()
