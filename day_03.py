#!/usr/bin/env python
import sys
import itertools as it
import more_itertools as mit
from rich import print

def grid_aligned_squares(trees):
    for y1, y2 in it.combinations(trees,2):
        for x1,x2 in it.combinations(trees[y1] & trees[y2], 2):
            if abs(x1-x2)==abs(y1-y2):
                yield complex(x1,y1),complex(x1,y2),complex(x2,y1),complex(x2,y2)

def print_squares(squares, trees):
    for square in squares:
        for y in range(max(trees)+1):
            line = []
            for x in range(max(it.chain.from_iterable(trees.values()))+1):
                if complex(x,y) in square:
                    line.append("[bold green]#[/bold green]")
                elif x in trees[y]:
                    line.append("*")
                else:
                    line.append(".")
            print("".join(line))

        print(square)
        print()

def part_1(rawdata):
    trees = {i:{j for j, c in enumerate(row) if c == "#"} for i, row in enumerate(rawdata.strip().splitlines())}
    return mit.ilen(grid_aligned_squares(trees))


def all_squares(trees):
    yield from grid_aligned_squares(trees)

    # There are two cases for non-grid-aligned squares
    # the first is a quarter turn offset from grid alignment, eg:
    #            ..#..
    #            .....
    #            #...#
    #            .....
    #            ..#..
    # this will span 3 rows and columns, such that the middle row and
    # column are half way between the other two

    for y1,y2,y3 in it.combinations(trees, 3):
        if (y1+y3)/2 != y2:
            continue

        for x2 in trees[y1]&trees[y3]:
            for x1,x3 in it.combinations(trees[y2], 2):
                if (x1+x3)/2 != x2:
                    continue

                yield complex(x2,y1), complex(x3,y2), complex(x2,y3), complex(x1,y2)

    # The second case spans 4 rows, eg:
    #        ....#..
    #        .......
    #        #......
    #        .......
    #        ......#
    #        .......
    #        ..#....
    # By taking the points cyclicly, we can check equality of all 4 sides
    # and hope that this only being day 3, rhombuses are impossible by constraint

    for y1,y2,y3,y4 in it.combinations(trees, 4):
        for x1,x2,x3,x4 in it.product(trees[y1],trees[y2],trees[y3],trees[y4]):
            p1, p2, p3, p4 = complex(x1,y1), complex(x2,y2), complex(x3,y3), complex(x4,y4)
            if abs(p1-p2) == abs(p1-p3) == abs(p3-p4) == abs(p2-p4):
                yield p1,p2,p3,p4

def part_2(rawdata):
    trees = {i:{j for j, c in enumerate(row) if c == "#"} for i, row in enumerate(rawdata.strip().splitlines())}
    squares = list(all_squares(trees))
    print_squares(squares, trees)
    print(len(squares))
    return len(squares)
    # return mit.ilen(all_squares(trees))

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

@pytest.mark.parametrize("data, result",
     # [(ex.input_data, ex.answer_b) for ex in puzzle.examples])
[("""
#...#
.....
.....
.....
#...#""", 1),

("""
.#...
....#
.....
#....
...#.""", 1),

("""
..#..
.....
#...#
.....
..#..""", 1),

("""
....#..
.......
#......
.......
......#
.......
..#....""", 1),

("""
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""", 6),

("""
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""", 6),

("""
#.###
.##.#
##.##
.#.#.
.##.#""", 5),

("""
#######
#######
#######
#######
#######
#######
#######""", 196)
])
def test_part_2(data, result):
    assert part_2(data) == result

if __name__ == "__main__":
    res = pytest.main([__file__])
    if res:
        sys.exit(res.value)

    # submit(part_1(puzzle.input_data), part="a", reopen=False)
    # submit(part_2(puzzle.input_data), part="b", reopen=False)
    # part_2("""
# #.###
# .##.#
# ##.##
# .#.#.
# .##.#""")
