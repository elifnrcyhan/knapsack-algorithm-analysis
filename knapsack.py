"""0/1 knapsack algorithms used by the project."""

from dataclasses import dataclass
from typing import List, Sequence, Tuple


@dataclass(frozen=True)
class Item:
    name: str
    weight: int
    value: int


@dataclass(frozen=True)
class Solution:
    value: int
    weight: int
    indices: Tuple[int, ...]


def _solution(items: Sequence[Item], indices: Sequence[int]) -> Solution:
    return Solution(sum(items[i].value for i in indices), sum(items[i].weight for i in indices), tuple(indices))


def brute_force(items: Sequence[Item], capacity: int) -> Solution:
    """Try every subset. Exact; time Θ(2^n), extra space Θ(n)."""
    best = Solution(0, 0, ())
    n = len(items)
    for mask in range(1 << n):
        weight = value = 0
        chosen: List[int] = []
        for i, item in enumerate(items):
            if mask & (1 << i):
                weight += item.weight
                if weight > capacity:
                    break
                value += item.value
                chosen.append(i)
        else:
            if value > best.value:
                best = Solution(value, weight, tuple(chosen))
    return best


def greedy(items: Sequence[Item], capacity: int) -> Solution:
    """Take feasible items by descending value/weight ratio. A heuristic for 0/1."""
    order = sorted(range(len(items)), key=lambda i: items[i].value / items[i].weight, reverse=True)
    chosen: List[int] = []
    remaining = capacity
    for i in order:
        if items[i].weight <= remaining:
            chosen.append(i)
            remaining -= items[i].weight
    return _solution(items, chosen)


def _fractional_bound(items: Sequence[Item], start: int, capacity: int) -> float:
    """Return a fractional-relaxation bound for an already ratio-sorted suffix."""
    total = 0.0
    remaining = capacity
    # ``backtracking`` sorts once before recursion.  Keeping that order here
    # avoids an O(n log n) sort at every search node.
    for item in items[start:]:
        if item.weight <= remaining:
            remaining -= item.weight
            total += item.value
        else:
            total += item.value * remaining / item.weight
            break
    return total


def backtracking(items: Sequence[Item], capacity: int) -> Solution:
    """Exact include/exclude search with fractional upper-bound pruning."""
    order = sorted(range(len(items)), key=lambda i: items[i].value / items[i].weight, reverse=True)
    ordered = [items[i] for i in order]
    best_value = 0
    best_indices: Tuple[int, ...] = ()

    def visit(position: int, remaining: int, value: int, chosen: List[int]) -> None:
        nonlocal best_value, best_indices
        if position == len(ordered):
            if value > best_value:
                best_value, best_indices = value, tuple(chosen)
            return
        if value + _fractional_bound(ordered, position, remaining) <= best_value:
            return
        item = ordered[position]
        if item.weight <= remaining:
            chosen.append(order[position])
            visit(position + 1, remaining - item.weight, value + item.value, chosen)
            chosen.pop()
        visit(position + 1, remaining, value, chosen)

    visit(0, capacity, 0, [])
    return _solution(items, best_indices)


def memoization(items: Sequence[Item], capacity: int) -> Solution:
    """Top-down DP. Time Θ(nW), extra space Θ(nW)."""
    # Use an explicit stack for the top-down dependency order.  This keeps
    # memoization demand-driven while avoiding Python recursion-depth limits
    # for the assignment's n=1000 input.
    memo = {}
    stack = [(0, capacity, False)]
    while stack:
        i, remaining, expanded = stack.pop()
        key = (i, remaining)
        if key in memo:
            continue
        if i == len(items) or remaining == 0:
            memo[key] = 0
            continue
        if not expanded:
            stack.append((i, remaining, True))
            stack.append((i + 1, remaining, False))
            if items[i].weight <= remaining:
                stack.append((i + 1, remaining - items[i].weight, False))
            continue
        skip = memo[(i + 1, remaining)]
        if items[i].weight > remaining:
            memo[key] = skip
        else:
            take = items[i].value + memo[(i + 1, remaining - items[i].weight)]
            memo[key] = max(skip, take)

    value = memo[(0, capacity)]
    chosen: List[int] = []
    remaining = capacity
    for i in range(len(items)):
        if items[i].weight <= remaining and memo[(i, remaining)] == items[i].value + memo[(i + 1, remaining - items[i].weight)]:
            chosen.append(i)
            remaining -= items[i].weight
    return Solution(value, sum(items[i].weight for i in chosen), tuple(chosen))


def tabulation(items: Sequence[Item], capacity: int) -> Solution:
    """Bottom-up DP with reconstruction. Time Θ(nW), extra space Θ(nW)."""
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        item = items[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if item.weight <= w:
                dp[i][w] = max(dp[i][w], item.value + dp[i - 1][w - item.weight])
    chosen: List[int] = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(i - 1)
            w -= items[i - 1].weight
    chosen.reverse()
    return Solution(dp[n][capacity], sum(items[i].weight for i in chosen), tuple(chosen))
