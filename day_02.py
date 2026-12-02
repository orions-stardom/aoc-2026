#!/usr/bin/env python
import sys
from collections import Counter
import itertools as it
from math import prod

def waypoint_distance(here_colour, there_colour):
    colours = "roygbv"
    here = colours.index(here_colour)
    there = colours.index(there_colour)
    return (there - here) % len(colours) or len(colours)

def part_1(rawdata):
    return sum(waypoint_distance(here,there) for here,there in it.pairwise("r"+rawdata))

def part_2(rawdata):
    here = "r"
    distance = 0
    candidates = Counter(rawdata)

    while candidates:
        there = max(candidates, key=lambda c: waypoint_distance(here, c))
        distance += waypoint_distance(here, there)
        candidates.subtract(there)
        if not candidates[there]:
            # Counter will happily hold zero and negative values
            del candidates[there]
        here = there

    return distance


from aocd import puzzle, submit
import pytest

@pytest.mark.parametrize("here,there,expect",
   [("r","o",1), ("o","b",3), ("b","b",6), ("b","v",1), ("v","b",5)])
def test_distance(here, there, expect):
    assert waypoint_distance(here, there) == expect

@pytest.mark.parametrize("data, result",
#   [(ex.input_data, ex.answer_a) for ex in puzzle.examples])
    [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)])
def test_part_1(data, result):
    assert part_1(data) == result

@pytest.mark.parametrize("data, result",
     # [(ex.input_data, ex.answer_b) for ex in puzzle.examples])
    [("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)])
def test_part_2(data, result):
    assert part_2(data) == result

if __name__ == "__main__":
    res = pytest.main([__file__])
    if res:
        sys.exit(res.value)

    submit(part_1(puzzle.input_data), part="a", reopen=False)
    submit(part_2(puzzle.input_data), part="b", reopen=False)
