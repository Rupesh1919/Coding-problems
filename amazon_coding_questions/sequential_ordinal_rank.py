"""2102. Sequentially Ordinal Rank Tracker

The ith get() returns the ith best location added so far.
Higher scores rank first. Equal scores rank by name in ascending order.
"""
import heapq

class Location:
    def __init__(self,name,score):
        self.name=name
        self.score=score

    def __lt__(self,other):
        if self.score==other.score:
            return self.name>other.name
        return self.score<other.score


class SORTracker:
    def __init__(self):
        # TODO: Initialize the tracker.
        self.left=[]
        self.right=[]

    def add(self, name: str, score: int) -> None:
        # TODO: Add a location.
        heapq.heappush(self.left,Location(name,score))
        worst=heapq.heappop(self.left)
        heapq.heappush(self.right,(-worst.score,worst.name))
        

    def get(self) -> str:
        # TODO: Return the location for this query.
        score,name=heapq.heappop(self.right)
        heapq.heappush(self.left,Location(name,-score))
        return name


def main() -> None:
    # A (name, score) tuple calls add(). A string is the expected result of get().
    test_cases = [
        ("LeetCode example", [
            ("bradford", 2), ("branford", 3), "branford",
            ("alps", 2), "alps",
            ("orland", 2), "bradford",
            ("orlando", 3), "bradford",
            ("alpine", 2), "bradford", "orland",
        ]),
        ("Single location", [("a", 1), "a"]),
        ("Score and name length limits", [
            ("a", 1), ("zzzzzzzzzz", 100_000), "zzzzzzzzzz", "a",
        ]),
        ("Consecutive queries", [
            ("bay", 4), ("peak", 9), ("lake", 2), ("hill", 6),
            "peak", "hill", "bay", "lake",
        ]),
        ("Equal scores and shared prefixes", [
            ("alps", 5), ("al", 5), ("alpine", 5), ("alp", 5),
            "al", "alp", "alpine", "alps",
        ]),
        ("New best after every query", [
            ("bay", 1), "bay", ("hill", 2), "bay", ("peak", 3), "bay",
        ]),
        ("New worst after every query", [
            ("peak", 3), "peak", ("hill", 2), "hill", ("bay", 1), "bay",
        ]),
        ("Tie inserted before a previous result", [
            ("beta", 7), ("delta", 7), "beta",
            ("alpha", 7), "beta", ("gamma", 7), "delta", "gamma",
        ]),
        ("Multiple additions between queries", [
            ("lake", 5), ("bay", 1), "lake",
            ("peak", 9), ("hill", 8), ("park", 3),
            "hill", "lake", "park", "bay",
        ]),
    ]

    passed = 0
    for label, steps in test_cases:
        tracker = SORTracker()
        query = 0
        for step in steps:
            if isinstance(step, tuple):
                tracker.add(*step)
                continue

            query += 1
            actual = tracker.get()
            if actual != step:
                print(f"FAIL: {label} | get #{query} | expected={step!r} | got={actual!r}")
                break
        else:
            passed += 1
            print(f"PASS: {label}")

    print(f"\n{passed}/{len(test_cases)} test cases passed.")
    if passed != len(test_cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
