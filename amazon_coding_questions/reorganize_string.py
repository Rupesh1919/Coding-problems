"""Reorganize String

Given a string s, rearrange its characters so that no two adjacent
characters are the same. Return any valid rearrangement, or return ""
if no such rearrangement is possible.

Example 1
    Input: s = "aab"
    Output: "aba"

Example 2
    Input: s = "aaab"
    Output: ""

Constraints
    1 <= len(s) <= 500
    s consists of lowercase English letters.
"""

from collections import Counter


class Solution:
    def reorganizeString(self, s: str) -> str:
        # TODO: Write your solution here.
        pass


def is_valid(s: str, result: str, possible: bool) -> bool:
    if not possible:
        return result == ""
    return (
        isinstance(result, str)
        and Counter(result) == Counter(s)
        and all(a != b for a, b in zip(result, result[1:]))
    )


def main() -> None:
    # Each case specifies whether a valid rearrangement exists.
    test_cases = [
        ("Example 1", "aab", True),
        ("Example 2", "aaab", False),
        ("Single character", "z", True),
        ("Identical pair", "aa", False),
        ("All distinct", "abcde", True),
        ("Already valid", "abab", True),
        ("Multiple valid answers", "aabbcc", True),
        ("Odd length, possible", "aaabc", True),
        ("Odd length, impossible", "aaaab", False),
        ("Maximum length, possible", "a" * 250 + "b" * 250, True),
        ("Maximum length, impossible", "a" * 251 + "b" * 249, False),
    ]

    passed = 0
    for name, s, possible in test_cases:
        actual = Solution().reorganizeString(s)
        if is_valid(s, actual, possible):
            passed += 1
            print(f"PASS: {name}")
        else:
            expected = "any valid rearrangement" if possible else '""'
            print(f"FAIL: {name} | s={s!r} | expected={expected} | got={actual!r}")

    print(f"\n{passed}/{len(test_cases)} test cases passed.")
    if passed != len(test_cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
