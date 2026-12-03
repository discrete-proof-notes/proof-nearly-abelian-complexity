from collections import deque
from functools import lru_cache


def near_class(suffix, ones):
    before = suffix.rstrip("1")
    run = 0 if "1" not in before else len(before) - len(before.rstrip("0"))
    return ones, run


@lru_cache(None)
def paper_states(n):
    """(parity of 1-based start, last up to seven bits, total ones)."""
    if n == 1:
        return {(p, str(v), v) for p in range(2) for v in range(2)}
    states = set()
    for parity in (0, 1):
        evens = (n + 1 - parity) // 2
        odds = n - evens
        for child_parity, tail, weight in paper_states(evens):
            first_odd = (child_parity - parity) % 2
            suffix = []
            for i in range(max(0, n - 7), n):
                if i % 2 == parity:
                    index = (i - parity) // 2
                    suffix.append(tail[index - evens])
                else:
                    index = (i - (1 - parity)) // 2
                    suffix.append(str((first_odd + index) % 2))
            ones = weight + odds // 2 + (odds % 2) * first_odd
            states.add((parity, "".join(suffix), ones))
    return states


def near_paper(n):
    if n == 0:
        return 1
    return len({near_class(tail, w) for _, tail, w in paper_states(n)})


def mu(word):
    return "".join("01" if v == "0" else "10" for v in word)


def tm_states(n):
    """Exact finite base cases from aligned length-2 factors."""
    words = {"00", "01", "10", "11"}
    block_size = 1
    while block_size < n:
        words = {mu(w) for w in words}
        block_size *= 2
    return frozenset((v[0], v[-7:], 2 * v.count("1") - n)
                     for w in words for i in range(len(w) - n + 1)
                     for v in [w[i:i+n]])


def trim_states(parent, head, tail):
    result = set()
    for first, suffix, _ in parent:
        expanded = mu(suffix)
        if tail:
            expanded = expanded[:-1]
        delta = head + tail - 2 * (head * int(first) + tail * (1 - int(suffix[-1])))
        result.add((str(int(first) ^ head), expanded[-7:], delta))
    return frozenset(result)


def tm_closure():
    """Exhaust all triples (S(n), S(n+1), S(n+2)) under binary digits."""
    seeds = [(n % 2, *(tm_states(n + j) for j in range(3))) for n in range(8, 16)]
    seen = set(seeds)
    todo = deque(seeds)
    while todo:
        parity, a, b, c = todo.popleft()
        outputs = {near_class(tail, delta) for _, tail, delta in a}
        assert len(outputs) == (4 if parity else 6)
        # For fixed n the imbalance 2*ones-n labels exactly the same classes as ones.
        x0 = trim_states(a, 0, 0) | trim_states(b, 1, 1)
        x1 = trim_states(b, 0, 1) | trim_states(b, 1, 0)
        x2 = trim_states(b, 0, 0) | trim_states(c, 1, 1)
        x3 = trim_states(c, 0, 1) | trim_states(c, 1, 0)
        for nxt in [(0, x0, x1, x2), (1, x1, x2, x3)]:
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    small = [len({near_class(t, d) for _, t, d in tm_states(n)}) for n in range(1, 8)]
    assert small == [2, 4, 5, 6, 4, 6, 4]
    return len(seen)

if __name__ == "__main__":
    assert tm_closure() == 13
    length = 7000
    paper = "".join(str(((i // (i & -i)) % 4) // 2) for i in range(1, length + 1))
    for n in range(1, 42):
        words = {paper[i:i+n] for i in range(length-n+1)}
        assert len({near_class(w, w.count("1")) for w in words}) == near_paper(n)
    print("All 13 Thue–Morse closure states and 41 paperfolding lengths checked.")
