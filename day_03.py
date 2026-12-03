#!/usr/bin/env python
import sys
import itertools as it
from rich import print

def part_1_slow(rawdata):
    trees = { i+j*1j for i, row in enumerate(rawdata.strip().splitlines()) for j, c in enumerate(row) if c == "#"}

    def is_square(z1, z2, z3, z4):
        try:
            x1, x2 = {z1.real, z2.real, z3.real, z4.real}
            y1, y2 = {z1.imag, z2.imag, z3.imag, z4.imag}
        except ValueError:
            return False

        return abs(x1-x2) == abs(y1-y2)
    squares = {zs for zs in it.combinations(trees,4) if is_square(*zs) }
    return len(squares)

def part_1(rawdata):
    trees = {i:{j for j, c in enumerate(row) if c == "#"} for i, row in enumerate(rawdata.strip().splitlines())}
    return sum(sum(abs(x1-x2)==abs(y1-y2) for x1,x2 in it.combinations(trees[y1] & trees[y2], 2)) for y1, y2 in it.combinations(trees,2)) 

def part_2(rawdata):
    pass

from aocd import puzzle, submit
import pytest

@pytest.mark.parametrize("data, result", 
                         # [(ex.input_data, ex.answer_a) for ex in puzzle.examples])
[("""
#...#
.....
.....
.....
#...#""", 1),

("""
.#..#
.....
.....
.#..#
.....""", 1),

("""
.....
.....
.##..
.##..
.....""", 1),

("""
#.###
.##.#
##.##
.#.#.
.##.#""", 1),

("""#..#
.##.
.##.
#..#""", 2),

("""
#...#
.....
..#.#
.....
#.#.#""", 2),

("""
#...#..
.......
..#...#
.......
#...#..
.......
..#...#""", 2),

("""
.##..
.##.#
.....
#.##.
..##.""", 2),

("""
#.#.#
.....
#.#.#
.....
#.#.#""", 5),

("""
#####
#####
#####
#####
#####""", 30)

])
def test_part_1(data, result):
    assert part_1(data) == result

# @pytest.mark.parametrize("data, result",
#      [(ex.input_data, ex.answer_b) for ex in puzzle.examples])
# def test_part_2(data, result):
#     assert part_2(data) == result

if __name__ == "__main__":
    res = pytest.main([__file__])
    if res:
        sys.exit(res.value)

    submit(part_1(puzzle.input_data), part="a", reopen=False)
    submit(part_2(puzzle.input_data), part="b", reopen=False)
