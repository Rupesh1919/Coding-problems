"""2355. Maximum Number of Books You Can Take

Return the maximum total you can take from contiguous shelves when
the number taken must strictly increase from left to right.
few things to remember is:
From left to right the analogy is that books[left]-left<=books[right]-right 
[8,5,2]-> taking at 2:books[1]-1<=books[2]-2 the analogy if you want to end at 2: then you can take only 1 from left
"""


class Solution:
    def maximumBooks(self, books: list[int]) -> int:
        # TODO: Write your solution here.
        stack=[]
        dp=[0]*len(books)
        max_ans=float('-inf')
        for i, available in enumerate(books):
            key=available-i
            while stack and books[stack[-1]]-stack[-1]>=key:
                stack.pop()
            j=stack[-1] if stack else -1
            count=min(i-j,available)
            first=available-count+1
            dp[i]=((first+available)*count)//2
            if j!=-1:
                dp[i]+=dp[j]
            max_ans=max(dp[i],max_ans)
            stack.append(i)
        return max_ans


def main() -> None:
    test_cases = [
        ("Example 1", [8, 5, 2, 7, 9], 19),
        ("Example 2", [7, 0, 3, 4, 5], 12),
        ("Example 3", [8, 2, 3, 7, 3, 4, 0, 1, 4, 3], 13),
        ("Single empty shelf", [0], 0),
        ("Single full shelf", [100_000], 100_000),
        ("All empty", [0, 0, 0, 0], 0),
        ("One book per shelf", [1, 1, 1], 1),
        ("Equal counts", [5, 5, 5], 12),
        ("Strictly increasing", [1, 3, 6, 10], 20),
        ("Strictly decreasing", [5, 4, 3, 2, 1], 7),
        ("Best single shelf", [10, 1, 2], 10),
        ("Best section in the middle", [0, 2, 4, 7, 0, 5], 13),
        ("Repeated empty shelves", [2, 3, 0, 0, 4, 5], 9),
        ("Dip between tall shelves", [9, 2, 9], 12),
        ("Maximum length and counts", [100_000] * 100_000, 5_000_050_000),
    ]

    passed = 0
    for name, books, expected in test_cases:
        actual = Solution().maximumBooks(books.copy())
        if actual == expected:
            passed += 1
            print(f"PASS: {name}")
        else:
            values = books if len(books) <= 10 else f"{len(books)} shelves"
            print(f"FAIL: {name} | books={values} | expected={expected} | got={actual}")

    print(f"\n{passed}/{len(test_cases)} test cases passed.")
    if passed != len(test_cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
