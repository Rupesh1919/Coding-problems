"""LeetCode 545. Boundary of Binary Tree."""

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def boundaryOfBinaryTree(self, root: TreeNode) -> List[int]:
        # TODO: Implement your solution here.
        def isLeaf(node):
            return not node.left and not node.right
        result=[]
        if not root:
            return result
        result.append(root.val)
        curr=root.left
        while curr:
            if not isLeaf(curr):
                result.append(curr.val)
            curr=curr.left if curr.left else curr.right
        stack=[root]
        while stack:
            curr=stack.pop()
            if isLeaf(curr):
                result.append(curr.val)
            else:
                if curr.right:
                    stack.append(curr.right)
                if curr.left:
                    stack.append(curr.left)
        right=[]
        curr=root.right
        while curr:
            if not isLeaf(curr):
                right.append(curr.val)
            curr=curr.right if curr.right else curr.left
        result.extend(right[::-1])
        return result


def build_tree(values: List[Optional[int]]) -> TreeNode:
    """Build a nonempty tree from LeetCode level order. None marks a missing child."""
    root = TreeNode(values[0])
    parents = deque([root])
    children = iter(values[1:])
    while parents:
        parent = parents.popleft()
        left = next(children, None)
        right = next(children, None)
        if left is not None:
            parent.left = TreeNode(left)
            parents.append(parent.left)
        if right is not None:
            parent.right = TreeNode(right)
            parents.append(parent.right)
    return root


def main() -> None:
    # Each case contains a name, level-order input, and expected boundary.
    test_cases = [
        ("Given example", [1, 2, 3, 4, 5, 6, 7], [1, 2, 4, 5, 6, 7, 3]),
        ("Single node", [0], [0]),
        ("Only left leaf", [1, 2], [1, 2]),
        ("Only right leaf", [1, None, 2], [1, 2]),
        ("Two leaves", [0, -1000, 1000], [0, -1000, 1000]),
        ("Left skewed", [1, 2, None, 3, None, 4], [1, 2, 3, 4]),
        ("Right skewed", [1, None, 2, None, 3, None, 4], [1, 4, 3, 2]),
        ("Only left subtree", [1, 2, None, 3, 4, None, None, 5, 6], [1, 2, 3, 5, 6]),
        ("Only right subtree", [1, None, 2, 3, 4], [1, 3, 4, 2]),
        (
            "Both boundaries turn inward",
            [1, 2, 3, None, 4, 5, None, 6, None, None, 7],
            [1, 2, 4, 6, 7, 5, 3],
        ),
        (
            "Interior nodes and leaves at different depths",
            [1, 2, 3, 4, 5, 6, None, None, None, 7, 8, 9, 10],
            [1, 2, 4, 7, 8, 9, 10, 6, 3],
        ),
        (
            "Four full levels",
            list(range(1, 16)),
            [1, 2, 4, 8, 9, 10, 11, 12, 13, 14, 15, 7, 3],
        ),
    ]

    passed = 0
    for name, values, expected in test_cases:
        root = build_tree(values)
        try:
            actual = Solution().boundaryOfBinaryTree(root)
        except NotImplementedError as error:
            raise SystemExit(str(error))
        except Exception as error:
            print(f"FAIL: {name} | {type(error).__name__}: {error}")
            continue

        if actual == expected:
            passed += 1
            print(f"PASS: {name}")
        else:
            print(f"FAIL: {name} | root={values} | expected={expected} | got={actual}")

    print(f"\n{passed}/{len(test_cases)} test cases passed.")
    if passed != len(test_cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
