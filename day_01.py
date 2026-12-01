#!/usr/bin/env python
import sys
from collections import Counter
from math import prod

def part_1(rawdata):
    count = Counter(int(x) for x in rawdata.splitlines())
    return str(prod(x for x,_ in count.most_common()[:3]))

def part_2(rawdata):
    count = Counter(int(x) for x in rawdata.splitlines())
    return str(prod(x for x,_ in count.most_common()[-3:]))

from aocd import puzzle, submit
import pytest

@pytest.mark.parametrize("data, result",
     [(ex.input_data, ex.answer_a) for ex in puzzle.examples])
def test_part_1(data, result):
    assert part_1(data) == result

@pytest.mark.parametrize("data, result",
     [(ex.input_data, ex.answer_b) for ex in puzzle.examples])
def test_part_2(data, result):
    assert part_2(data) == result

if __name__ == "__main__":
    res = pytest.main([__file__])
    if res:
        sys.exit(res.value)

    submit(part_1(puzzle.input_data), part="a", reopen=False)
    submit(part_2(puzzle.input_data), part="b", reopen=False)
