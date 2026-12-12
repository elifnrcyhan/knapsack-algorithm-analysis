from knapsack import Item, greedy, tabulation


# Real-world item weights and the bag capacity use grams consistently.
ITEMS = [
    Item("Laptop", 2200, 950), Item("Tablet", 600, 420), Item("Power bank", 450, 180), Item("Water bottle", 700, 90),
    Item("Notebook", 300, 75), Item("Camera", 900, 500), Item("Lens", 650, 360), Item("Headphones", 350, 240),
    Item("First-aid kit", 250, 160), Item("Jacket", 800, 210), Item("Umbrella", 500, 110), Item("Flash drive", 80, 80),
    Item("Charger", 180, 130), Item("Mouse", 120, 95), Item("Keyboard", 500, 170), Item("Book", 650, 120),
    Item("Snack", 200, 70), Item("Sunglasses", 100, 100), Item("Power adapter", 300, 150), Item("Hard disk", 550, 310),
    Item("Towel", 350, 60), Item("Hand sanitizer", 150, 55), Item("Multitool", 220, 140), Item("Compass", 100, 65),
    Item("Gloves", 180, 70), Item("Cap", 100, 45), Item("Rain cover", 220, 100), Item("Cable set", 240, 125),
    Item("Microphone", 400, 260), Item("Tripod", 750, 290), Item("SSD", 100, 230), Item("E-reader", 250, 280),
]

CAPACITY_GRAMS = 5000


def show(label, solution):
    names = ", ".join(ITEMS[i].name for i in solution.indices)
    print("Ağırlık birimi: gram")
    print(f"{label}: değer={solution.value}, ağırlık={solution.weight}, seçimler={names}")


if __name__ == "__main__":
    capacity = CAPACITY_GRAMS
    greedy_solution = greedy(ITEMS, capacity)
    optimal_solution = tabulation(ITEMS, capacity)
    show("Açgözlü", greedy_solution)
    show("DP optimum", optimal_solution)
    print(f"Değer farkı (DP - açgözlü): {optimal_solution.value - greedy_solution.value}")
    print(f"Açgözlü sapması: {100 * (optimal_solution.value - greedy_solution.value) / optimal_solution.value:.2f}%")
