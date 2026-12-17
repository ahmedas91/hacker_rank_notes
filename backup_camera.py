# backup_camera.py
"""
PROBLEM 1: BACKUP CAMERA

A shop's main security camera keeps breaking. For each minute i of the
day you know two things:
    visitors[i] = how many people walk in during minute i
    broken[i]   = 1 if the main camera is broken during minute i,
                  0 if it works

A visitor is recorded if the main camera works in the minute they walk in.

You also have a backup camera. You can switch it on once, and then it
records for exactly k minutes in a row. While it is on, everyone who
walks in is recorded, even if the main camera is broken.

Return the largest number of visitors you can record.

Example
    visitors = [3, 1, 4, 1, 5, 9, 2, 6]
    broken   = [0, 1, 1, 0, 1, 0, 1, 1]
    k = 3
    Answer: 22

    Switch the backup on for minutes 2, 3 and 4. Then minutes 0, 2, 3,
    4 and 5 are recorded: 3 + 4 + 1 + 5 + 9 = 22. Minutes 1, 6 and 7
    are broken and not covered, so those visitors are missed.
    Covering minutes 5, 6 and 7 instead (to catch the 6 visitors in
    minute 7) records only 21.

Constraints
    1 <= k <= len(visitors) <= 200,000
    len(broken) == len(visitors)
    0 <= visitors[i] <= 1,000
    broken[i] is 0 or 1

The last test is a speed test: 200,000 minutes, 3 seconds allowed.
"""

# Stuck, or want to check which technique this is? Set HINT to 1, 2 or 3
# and run the file again. Each hint gives away a little more.
HINT = 0

visitors = [3, 1, 4, 1, 5, 9, 2, 6]
broken   = [0, 1, 1, 0, 1, 0, 1, 1]
k = 3

def max_recorded(visitors: list[int], broken: list[int], k: int) -> int:

    not_active = 0
    window_sum = 0
    l = 0
    largest = 0
    total = 0

    for r in range(len(visitors)):
        total += visitors[r]
        if broken[r] != 0:
            not_active += visitors[r]
            window_sum += visitors[r]
        if r-l+1 == k:
            largest = max(window_sum, largest)
            if broken[l] != 0:
                window_sum -= visitors[l]
            l += 1

    return total - not_active + largest

# %%
max_recorded(visitors, broken, k)



# ======================================================================
#  TESTS: no need to read or change anything below. Just run the file.
# ======================================================================
import codecs
import threading
import time
import traceback

TESTS = [
    # (what it checks, (visitors, broken, k), expected answer)
    ('the example',
     ([3, 1, 4, 1, 5, 9, 2, 6], [0, 1, 1, 0, 1, 0, 1, 1], 3),
     22),
    ('camera never broken', ([2, 3, 4], [0, 0, 0], 2), 9),
    ('camera always broken', ([2, 3, 4, 1], [1, 1, 1, 1], 2), 7),
    ('k = 1', ([5, 8, 2, 7], [0, 1, 0, 1], 1), 15),
    ('backup covers the whole day', ([4, 0, 6, 2], [1, 0, 1, 1], 4), 12),
    ('best window at the very start',
     ([10, 10, 1, 1, 1], [1, 1, 1, 0, 1], 2),
     21),
    ('best window at the very end',
     ([1, 1, 1, 1, 10, 10], [1, 0, 1, 0, 1, 1], 2),
     22),
    ('one minute', ([5], [1], 1), 5),
    ('nobody visits', ([0, 0, 0], [1, 0, 1], 2), 0),
    ('a longer day',
     ([1, 5, 8, 8, 1, 3, 9, 9, 8, 6, 9, 8],
      [1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1],
      4),
     60),
]


def _big_input():
    """200,000 minutes of made-up data (the same on every computer)."""
    x, nums = 7, []
    for _ in range(400_000):
        x = (x * 1103515245 + 12345) % 2**31
        nums.append(x >> 16)
    visitors = [v % 1001 for v in nums[:200_000]]
    broken = [v % 2 for v in nums[200_000:]]
    return visitors, broken, 100_000


BIG_ANSWER = 74720608
BIG_LABEL = '200,000 minutes, k = 100,000'
SLOW_TIP = (
    '   Tip: when the window moves one step, add the minute that comes in\n'
    "   and subtract the one that leaves. Don't add up the whole window again."
)

# The hints are scrambled (ROT13) so you can't read them by accident.
_SECRET_HINTS = [
    ('Grpuavdhr: SVKRQ-FVMR fyvqvat jvaqbj.\n'
     'Pyhr: gur onpxhc pbiref rknpgyl x zvahgrf va n ebj. "Rknpgyl x\n'
     'vgrzf va n ebj" vf gur fvta bs n svkrq jvaqbj, yvxr Znk Fhz bs x\n'
     'naq Svaq Nyy Nantenzf.'),
    ('Fcyvg gur nafjre vagb gjb cnegf:\n'
     '  1. Ivfvgbef va zvahgrf jurer gur znva pnzren jbexf ner erpbeqrq\n'
     '     ab znggre jung. Nqq gurz hc bapr, orsber gur jvaqbj fgnegf.\n'
     '  2. Gur onpxhc bayl nqqf ivfvgbef sebz OEBXRA zvahgrf. Fyvqr n\n'
     '     jvaqbj bs fvmr x naq xrrc n ehaavat gbgny bs gubfr rkgen\n'
     '     ivfvgbef.\n'
     'Nafjre = cneg 1 + gur ovttrfg jvaqbj gbgny.'),
    ('Hfr nqq / purpx / erzbir, yvxr va Svaq Nyy Nantenzf. Sbe rnpu e:\n'
     '  - nqq:    vs oebxra[e] == 1, rkgen += ivfvgbef[e]\n'
     '  - purpx:  bapr gur jvaqbj vf shyy (e >= x - 1),\n'
     '            orfg = znk(orfg, rkgen)\n'
     '  - erzbir: y = e - x + 1 vf gur zvahgr nobhg gb yrnir, fb\n'
     '            vs oebxra[y] == 1, rkgen -= ivfvgbef[y]\n'
     'Erghea cneg1 + orfg.'),
]


def _call(func, args, seconds):
    """Runs func(*args) in the background and gives up after `seconds`."""
    box = {}

    def worker():
        try:
            box["answer"] = func(*args)
        except Exception as e:
            line = traceback.extract_tb(e.__traceback__)[-1].lineno
            box["error"] = f"{type(e).__name__}: {e} (line {line})"

    thread = threading.Thread(target=worker, daemon=True)
    start = time.perf_counter()
    thread.start()
    thread.join(seconds)
    return box, time.perf_counter() - start, thread.is_alive()


def _run_tests(func):
    print(f"Testing {func.__name__}()\n")
    passed = 0
    got_none = False
    for i, (label, args, expected) in enumerate(TESTS, 1):
        call = f"{func.__name__}({', '.join(repr(a) for a in args)})"
        box, _, stuck = _call(func, args, 1)
        if stuck:
            print(f"Test {i:2}: STUCK  {label}")
            print(f"          {call}")
            print("          Still running after 1 second: infinite loop?")
            print("          Does every loop move a pointer? Stopping here.")
            return
        if "error" in box:
            print(f"Test {i:2}: ERROR  {label}")
            print(f"          {call}")
            print(f"          {box['error']}")
        elif box["answer"] == expected:
            print(f"Test {i:2}: PASS   {label}")
            passed += 1
        else:
            print(f"Test {i:2}: FAIL   {label}")
            print(f"          {call}")
            print(f"          expected {expected!r}, got {box['answer']!r}")
            if box["answer"] is None:
                got_none = True

    print(f"\n{passed} of {len(TESTS)} tests passed.")
    if got_none:
        print("Got None? Your function has to `return` its answer.")
    if passed < len(TESTS):
        print("Pass them all to unlock the speed test.")
        return

    box, seconds, stuck = _call(func, _big_input(), 3)
    print(f"\nSpeed test ({BIG_LABEL}):")
    if stuck:
        print("   TOO SLOW: still running after 3 seconds. Your answers are")
        print("   right, but this method takes too long on big inputs.")
        print(SLOW_TIP)
    elif "error" in box:
        print(f"   ERROR: {box['error']}")
    elif box["answer"] != BIG_ANSWER:
        print(f"   FAIL: expected {BIG_ANSWER}, got {box['answer']!r}")
    else:
        print(f"   PASS in {seconds:.2f} seconds")
        print("\nEverything passed. Nice work!")


if __name__ == "__main__":
    _run_tests(max_recorded)  # the function you wrote at the top
    if HINT in (1, 2, 3):
        print(f"\nHINT {HINT}:")
        print(codecs.decode(_SECRET_HINTS[HINT - 1], "rot13"))
    elif HINT != 0:
        print("\nHINT should be 0, 1, 2 or 3.")
