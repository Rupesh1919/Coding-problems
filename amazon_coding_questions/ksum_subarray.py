"""2386. Find the K-Sum of an Array

Return the kth largest subsequence sum, counting equal sums separately.
The empty subsequence has sum 0.
"""
import heapq


class Solution:
    def kSum(self, nums: list[int], k: int) -> int:
        # TODO: Write your solution here.
        max_sum=0
        n=len(nums)
        for i in range(n):
            if nums[i]>0:
                max_sum+=nums[i]
            else:
                nums[i]=abs(nums[i])
        nums.sort()
        if k==1:
            return max_sum
        heap=[(nums[0],0)]
        for i in range(k-1):
            loss,i=heapq.heappop(heap)
            if i+1<n:
                heapq.heappush(heap,(loss+nums[i+1],i+1))
                heapq.heappush(heap, (loss-nums[i]+nums[i+1],i+1))
        return max_sum-loss


def main() -> None:
    test_cases = [
        ("Example 1", [2, 4, -2], 5, 2),
        ("Example 2", [1, -2, 3, 4, -10, 12], 16, 10),
        ("Single positive", [7], 2, 0),
        ("Single negative", [-7], 2, -7),
        ("All negative, first rank", [-8, -3, -1], 1, 0),
        ("All negative, middle rank", [-8, -3, -1], 4, -4),
        ("All positive", [1, 3, 5], 4, 5),
        ("Mixed signs, first rank", [-5, 3, 7], 1, 10),
        ("Mixed signs, last rank", [-5, 3, -7], 8, -12),
        ("Repeated elements", [4, 4, 4], 4, 8),
        ("Equal sums from different elements", [1, 2, 3], 5, 3),
        ("Zeros with mixed signs", [0, -2, 0, 5], 8, 3),
        ("All zeros", [0, 0, 0], 8, 0),
        ("Large negative sum", [-10**9] * 3, 8, -3_000_000_000),
        ("Maximum length and k", [10**9] * 100_000, 2000, 99_999_000_000_000),
    ]

    passed = 0
    for name, nums, k, expected in test_cases:
        actual = Solution().kSum(nums.copy(), k)
        if actual == expected:
            passed += 1
            print(f"PASS: {name}")
        else:
            values = nums if len(nums) <= 10 else f"{len(nums)} elements"
            print(f"FAIL: {name} | nums={values} | k={k} | expected={expected} | got={actual}")

    print(f"\n{passed}/{len(test_cases)} test cases passed.")
    if passed != len(test_cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
