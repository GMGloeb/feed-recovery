"""Finite trace check for duplicate suppression and ordered drain."""
from itertools import product

def replay(trace, capacity=2):
    frontier, pending, applied = 0, set(), []
    for event in trace:
        if event <= frontier or event in pending:
            continue
        if event > frontier + 1 and len(pending) >= capacity:
            return None, applied
        pending.add(event)
        while frontier + 1 in pending:
            frontier += 1
            pending.remove(frontier)
            applied.append(frontier)
        assert applied == list(range(1, frontier + 1))
    return frontier, applied

if __name__ == "__main__":
    total = 0
    for length in range(7):
        for trace in product((1,2,3), repeat=length):
            if max(trace.count(i) for i in (1,2,3)) > 2:
                continue
            frontier, applied = replay(trace)
            expected = next(i for i in range(1,5) if i not in trace) - 1
            assert frontier == expected
            total += 1
    assert replay([3,2], capacity=1) == (None, [])
    print(total, "traces passed")
