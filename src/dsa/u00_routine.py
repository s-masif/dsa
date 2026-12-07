"""Lesson 0.2: the worked example (best single buy-then-sell profit)."""


# --8<-- [start:brute]
def max_profit_brute(prices: list[int]) -> int:
    best = 0
    for buy in range(len(prices)):
        for sell in range(buy + 1, len(prices)):
            best = max(best, prices[sell] - prices[buy])
    return best
# --8<-- [end:brute]


# --8<-- [start:fast]
def max_profit(prices: list[int]) -> int:
    best = 0
    lowest_so_far = float("inf")  # cheapest earlier price
    for price in prices:
        # sell today, having bought on the cheapest earlier day
        best = max(best, price - lowest_so_far)
        # today becomes a possible buy day for later days
        lowest_so_far = min(lowest_so_far, price)
    return best
# --8<-- [end:fast]


def trace_max_profit(prices: list[int]) -> dict:
    steps, best, low, low_i = [], 0, float("inf"), None
    for i, price in enumerate(prices):
        cand = price - low
        best = max(best, cand)
        note = (f"Sell on day {i} at {price}: profit {price} - {low} = {cand}. Best so far {best}."
                if low_i is not None else f"Day {i}: no earlier day to buy on yet.")
        ptrs = {"today": ["prices", i]}
        if low_i is not None:
            ptrs["cheapest"] = ["prices", low_i]
        if price < low:
            low, low_i = price, i
            note += f" New cheapest price {price}."
        steps.append({"pointers": ptrs, "highlight": {"prices": [i]}, "dim": {"prices": list(range(i + 1, len(prices)))},
                      "vars": {"lowest_so_far": low, "best": best}, "note": note})
    return {"caption": "One pass: remember the cheapest earlier day.",
            "arrays": [{"name": "prices", "values": prices}], "steps": steps}


TRACES = {"max-profit": lambda: trace_max_profit([7, 1, 5, 3, 6, 4])}
