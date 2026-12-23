"""2340. Minimum Adjacent Swaps to Make a Valid Array

Return the minimum number of adjacent swaps needed to put a smallest
element first and a largest element last. The middle can be in any order.
"""


class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        # TODO: Write your solution here.
        min_index=0
        max_index=0
        n=len(nums)
        for i in range(n):
            if nums[i]<nums[min_index]:
                min_index=i
            if nums[i]>=nums[max_index]:
                max_index=i
        swaps=min_index+(n-1-max_index)
        if min_index>max_index:
            swaps-=1
        return swaps



def main() -> None:
    test_cases = [
        ("Example 1", [3, 4, 5, 5, 3, 1], 6),
        ("Example 2", [9], 0),
        ("Already valid, unsorted middle", [1, 4, 2, 3, 5], 0),
        ("All equal", [7, 7, 7, 7], 0),
        ("Reversed pair", [2, 1], 1),
        ("Descending", [5, 4, 3, 2, 1], 7),
        ("Minimum already first", [1, 5, 3, 2], 2),
        ("Maximum already last", [3, 2, 1, 5], 2),
        ("Both inside, minimum first", [3, 1, 5, 2, 4], 3),
        ("Both inside, maximum first", [3, 5, 1, 2, 4], 4),
        ("Repeated minimum", [4, 1, 3, 1, 5], 1),
        ("Repeated maximum", [1, 5, 3, 5, 2], 1),
        ("Both extremes repeated", [5, 5, 2, 1, 1], 5),
        ("Maximum length", list(range(100_000, 0, -1)), 199_997),
    ]

    passed = 0
    for name, nums, expected in test_cases:
        actual = Solution().minimumSwaps(nums.copy())
        if actual == expected:
            passed += 1
            print(f"PASS: {name}")
        else:
            values = nums if len(nums) <= 10 else f"{len(nums)} elements"
            print(f"FAIL: {name} | nums={values} | expected={expected} | got={actual}")

    print(f"\n{passed}/{len(test_cases)} test cases passed.")
    if passed != len(test_cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
