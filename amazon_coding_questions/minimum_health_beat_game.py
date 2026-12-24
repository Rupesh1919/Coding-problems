"""2214. Minimum Health to Beat Game

Return the minimum starting health needed to stay above zero through
every level. Armor can absorb up to its value on at most one level.
"""


class Solution:
    def minimumHealth(self, damage: list[int], armor: int) -> int:
        # TODO: Write your solution here.
        sum=0
        max_damage=0
        for num in damage:
            sum+=num
            if max_damage<num:
                max_damage=num
        if max_damage>=armor:
            return sum-armor+1
        elif max_damage<armor:
            return sum-max_damage+1


def main() -> None:
    test_cases = [
        ("Example 1", [2, 7, 4, 3], 4, 13),
        ("Example 2", [2, 5, 3, 4], 7, 10),
        ("Example 3", [3, 3, 3], 0, 10),
        ("No damage or armor", [0], 0, 1),
        ("All zero damage", [0, 0, 0], 10, 1),
        ("Single level, partial protection", [9], 4, 6),
        ("Single level, exact protection", [9], 9, 1),
        ("Single level, excess armor", [9], 100_000, 1),
        ("Largest hit first", [10, 2, 1], 8, 6),
        ("Largest hit last", [1, 2, 10], 10, 4),
        ("Repeated largest hit", [6, 1, 6, 2], 6, 10),
        ("Zero damage between hits", [0, 4, 0, 8, 0], 5, 8),
        ("Excess armor across multiple levels", [1, 1, 1, 1], 100, 4),
        ("Maximum length and damage", [100_000] * 100_000, 100_000, 9_999_900_001),
    ]

    passed = 0
    for name, damage, armor, expected in test_cases:
        actual = Solution().minimumHealth(damage.copy(), armor)
        if actual == expected:
            passed += 1
            print(f"PASS: {name}")
        else:
            values = damage if len(damage) <= 10 else f"{len(damage)} levels"
            print(f"FAIL: {name} | damage={values} | armor={armor} | "
                  f"expected={expected} | got={actual}")

    print(f"\n{passed}/{len(test_cases)} test cases passed.")
    if passed != len(test_cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
