# Advent of code solutions

This branch has solutions for 2026, for other years see the other branches:

- [2025](https://github.com/p7g/advent-of-code/tree/2025)
- [2024](https://github.com/p7g/advent-of-code/tree/2024)
- [2023](https://github.com/p7g/advent-of-code/tree/2023)
- [2022](https://github.com/p7g/advent-of-code/tree/2022)
- [2021](https://github.com/p7g/advent-of-code/tree/2021)
- [2020](https://github.com/p7g/advent-of-code/tree/2020)
- [2019](https://github.com/p7g/advent-of-code/tree/2019)

## Instructions if you wanna use Prelude.gob

1. Clone and build the [Turkey compiler](https://github.com/p7g/turkey), and add it to your `$PATH`
2. Grab the cookie named "session" from adventofcode.com after you've signed in and put that in a file called .aoc-session
3. Name your solution files like 01.gob (zero-padded to 2 digits)
4. Build the solution like `turkey build 01.gob` and run it like `./01`

Each solution should have a main function like `fun main() = aoc(part1, part2)`
where `part1` and `part2` are `[Debug a] fun(String) -> a`. The string parameter
is the cached input for the day inferred from the executable name.

To manually specify which day's input to use, use the `AOC_YEAR` and `AOC_DAY` environment variables.
