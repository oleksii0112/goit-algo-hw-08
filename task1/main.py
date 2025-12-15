import heapq


class Color:
    BLUE = "\033[94m"
    YELLOW = "\033[93m"
    GREEN = "\033[92m"
    RESET = "\033[0m"


def cable_connect(cables):
    total_cost = 0
    step = 0
    heapq.heapify(cables)

    while len(cables) > 1:
        cable_1 = heapq.heappop(cables)
        cable_2 = heapq.heappop(cables)
        step += 1
        print(f"{Color.BLUE}step {step}.\n{Color.YELLOW}took cable {cable_1}m and cable {cable_2}m{Color.RESET}")
        cables_sum = cable_1 + cable_2
        total_cost += cables_sum
        print(f"{Color.GREEN}cables sum: {cables_sum}m, total cost: {total_cost}m{Color.RESET}")
        heapq.heappush(cables, cables_sum)

    return total_cost


cables = [1,5,6,2,8,15,9,9]
answer = cable_connect(cables)
print(f"final cost is {answer}") 
