import heapq

def min_total_cost(cables):
    # якщо менше двох кабелів, витрат нема
    if len(cables) < 2:
        return 0
    
    heapq.heapify(cables)   # перетворюємо список на мін-купу
    total_cost = 0

    while len(cables) > 1:
        # беремо два найкоротших
        a = heapq.heappop(cables)
        b = heapq.heappop(cables)
        merged = a + b
        total_cost += merged
        # кладемо назад у купу
        heapq.heappush(cables, merged)

    return total_cost


# приклад використання
if __name__ == "__main__":
    cables = [8, 4, 6, 12]
    print("Мінімальні загальні витрати:", min_total_cost(cables))
