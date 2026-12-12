"""138. Copy List with Random Pointer

Given only the head of a linked list, return the head of a deep copy.
Each node has an integer value, a next pointer, and a random pointer
that can point to any node in the list (including itself) or None.

Create exactly n new nodes with the same values in the same order.
If an original pointer leads to node j, the corresponding pointer in
the copy must lead to copied node j. Preserve null pointers. No copied
pointer may refer to an original node. Leave the original list intact.

The examples show nodes in next order as [val, random_index] pairs.
random_index is a zero-based index or None for a null pointer.
Each output has the same representation as its input but new identities.

Example 1: [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
Example 2: [[1, 1], [2, 1]]
Example 3: [[3, None], [3, 0], [3, None]]

Constraints:
    0 <= n <= 1000
    -10**4 <= Node.val <= 10**4
    Node.random is None or points to a node in the list.
"""

from typing import Optional


class Node:
    def __init__(self, x: int, next: Optional["Node"] = None,
                 random: Optional["Node"] = None):
        self.val = x
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        # TODO: Implement your solution here.
        temp=head
        hash_map={}
        if not head:
            return None
        new_head=Node(temp.val)
        hash_map[temp]=new_head
        temp2=new_head
        while temp.next:
            temp2.next=Node(temp.next.val)
            hash_map[temp.next]=temp2.next
            temp=temp.next
            temp2=temp2.next
        current=head
        while current:
            hash_map[current].random=hash_map[current.random] if current.random else None
            current=current.next
        return new_head


def build_list(pairs):
    nodes = [Node(value) for value, _ in pairs]
    for i, (_, target) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        if target is not None:
            nodes[i].random = nodes[target]
    return nodes


def verify_copy(pairs, originals, head):
    copies = []
    original_ids = {id(node) for node in originals}
    current = head
    for i in range(len(pairs)):
        if current is None:
            raise AssertionError(f"Copy ends before node {i}")
        if id(current) in original_ids:
            raise AssertionError(f"Copy reuses an original node at index {i}")
        copies.append(current)
        current = current.next
    if current is not None:
        raise AssertionError("Copy has extra nodes or a cycle in next pointers")

    for label, nodes in [("Original", originals), ("Copy", copies)]:
        for i, (value, target) in enumerate(pairs):
            node = nodes[i]
            expected_next = nodes[i + 1] if i + 1 < len(nodes) else None
            expected_random = nodes[target] if target is not None else None
            if node.val != value:
                raise AssertionError(f"{label}[{i}].val expected {value}, got {node.val}")
            if node.next is not expected_next:
                raise AssertionError(f"{label}[{i}].next is incorrect")
            if node.random is not expected_random:
                raise AssertionError(f"{label}[{i}].random expected index {target}")


def main() -> None:
    test_cases = [
        ("Example 1", [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]),
        ("Example 2", [[1, 1], [2, 1]]),
        ("Example 3", [[3, None], [3, 0], [3, None]]),
        ("Empty list", []),
        ("Single null pointer", [[0, None]]),
        ("Single self pointer", [[-1, 0]]),
        ("All random pointers null", [[-10000, None], [0, None], [10000, None]]),
        ("Mutual random pointers", [[5, 1], [5, 0]]),
        ("Shared target", [[2, 2], [3, 2], [4, 2], [5, 2]]),
        ("Maximum length, random cycle", [[i, (i + 1) % 1000] for i in range(1000)]),
    ]

    passed = 0
    for name, pairs in test_cases:
        originals = build_list(pairs)
        head = originals[0] if originals else None
        try:
            result = Solution().copyRandomList(head)
            verify_copy(pairs, originals, result)
        except Exception as error:
            print(f"FAIL: {name} | {type(error).__name__}: {error}")
        else:
            passed += 1
            print(f"PASS: {name}")

    print(f"\n{passed}/{len(test_cases)} test cases passed.")
    if passed != len(test_cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
