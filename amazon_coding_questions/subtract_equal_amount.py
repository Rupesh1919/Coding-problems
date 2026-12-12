"""Make Array Zero by Subtracting Equal Amounts

Given an array nums of non-negative integers, return the minimum number
of operations needed to make every element zero.

In each operation:
1. Choose a positive integer x no greater than the smallest non-zero
   element in nums.
2. Subtract x from every positive element. Zeros stay unchanged.

Example 1
    Input: nums = [1, 5, 0, 3, 5]
    Output: 3
    Choose x = 1 to get [0, 4, 0, 2, 4].
    Choose x = 2 to get [0, 2, 0, 0, 2].
    Choose x = 2 to get [0, 0, 0, 0, 0].

Example 2
    Input: nums = [0]
    Output: 0
    Every element is already zero.
"""


class Solution:
    def minimumOperations(self, nums: list[int]) -> int:
        # TODO: Write your solution here.
        # result=0
        # current=[]
        # min=float('inf')
        # for num in nums:
        #     if num!=0:
        #         if num<min:
        #             min=num
        #         current.append(num)
        # if len(current)==0:
        #     return result
        # while len(current)>0:
        #     curr_arr=[]
        #     current_min=float('inf')
        #     for num in current:
        #         if num!=min:
        #             current_value=num-min
        #             if current_value<current_min:
        #                 current_min=current_value
        #             curr_arr.append(current_value)
        #     current=curr_arr
        #     min=current_min
        #     result+=1
        # return result
        unique=set()
        for num in nums:
            if num!=0:
                unique.add(num)
        return len(unique)


def main() -> None:
    test_cases = [
        ("Example 1", [1, 5, 0, 3, 5], 3),
        ("Example 2", [0], 0),
        ("All zeros", [0, 0, 0, 0], 0),
        ("Single positive", [100], 1),
        ("Equal positives", [7, 7, 7], 1),
        ("Zeros between positives", [0, 4, 0, 4, 0], 1),
        ("Increasing", [1, 2, 3, 4, 5], 5),
        ("Decreasing", [90, 50, 20, 10], 4),
        ("Repeated values", [8, 2, 8, 2, 2], 2),
        ("Mixed gaps", [100, 0, 1, 99, 10, 1, 100], 4),
    ]

    passed = 0
    for name, nums, expected in test_cases:
        actual = Solution().minimumOperations(nums.copy())
        if actual == expected:
            passed += 1
            print(f"PASS: {name}")
        else:
            print(f"FAIL: {name} | nums={nums} | expected={expected} | got={actual}")

    print(f"\n{passed}/{len(test_cases)} test cases passed.")
    if passed != len(test_cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
