# Лемешок Костянтин. Домашнє завдання 8 курсу "Алгоритми та структури даних"

# Завдання 1

# Уявіть, що вам на технічному інтерв'ю дають наступну задачу, яку треба розв'язати за допомогою купи.
# Є декілька мережевих кабелів різної довжини, їх потрібно об'єднати по два за раз в один кабель, використовуючи з'єднувачі, у порядку, який призведе до найменших витрат. Витрати на з'єднання двох кабелів дорівнюють їхній сумі довжин, а загальні витрати дорівнюють сумі з'єднання всіх кабелів.
# Завдання полягає в тому, щоб знайти порядок об'єднання, який мінімізує загальні витрати.

# Критерії прийняття
# Код виконується і повертає мінімальну з можливих сум загальних витрат.


import heapq

def min_cost_to_connect_cables(cables):
    """
    Calculates the minimum cost to connect a list of cables into one.
    The cost of connecting two cables is equal to the sum of their lengths.
    This function uses a greedy approach with a min-heap to always connect
    the two shortest available cables first.
    Args:
        cables (list[int]): A list of integers representing cable lengths.
    Returns:
        int: The minimum total cost to connect all cables.
    """

    if not cables or len(cables) <= 1:
        return 0
    
    heapq.heapify(cables)
    total_cost = 0
    
    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        
        current_connection_cost = first + second
        total_cost += current_connection_cost
        
        heapq.heappush(cables, current_connection_cost)
        
    return total_cost

if __name__ == "__main__":
    cables_1 = [8, 4, 6, 12]
    print(f"Cables: {cables_1}")
    print(f"Minimum cost: {min_cost_to_connect_cables(cables_1)}") 

    print("-" * 20)
    
    cables_2 = [10]
    print(f"Cables: {cables_2}")
    print(f"Minimum cost: {min_cost_to_connect_cables(cables_2)}")

    print("-" * 20)
    
    cables_3 = []
    print(f"Cables: {cables_3}")
    print(f"Minimum cost: {min_cost_to_connect_cables(cables_3)}")