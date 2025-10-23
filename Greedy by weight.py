class Item: #Class item that defines its name, value and weight. It helps to array all data from an item easily
    def __init__(self, name, value, weight):
        self.name = name
        self.value = int(value)
        self.weight = int(weight)

def file_reading(file):
    items = []
    capacity = None

    with open(file, "r") as file:
        for raw in file:
            line = raw.strip()
            if not line:
                continue 

            parts = [p.strip() for p in line.split(",")]

            # Capacity line reader: This is where the error was because I was looking to read "capacity" as the first part of the line, I changed it and it could read the file correctly with the format you indicated
            if len(parts) == 3 and parts[2] == "":
                capacity = int(parts[1])
                continue

            # Item line reader, uses a validation to check if the line is correctly formatted
            if len(parts) != 3:
                raise ValueError(f"Wrong item data format: {line}")
            name, value, weight = parts
            items.append(Item(name, value, weight))

    if capacity is None:
        raise ValueError("There’s no stated capacity in text file")

    return items, capacity #Gives back the items and the capacity read from the file


def greedy(items, capacity): 
    sorted_items = sorted(items, key=lambda x: x.weight) #Ordering part for the greedy algorithm, we use the built-in sorted function beacuse I find it efficient than applying a sorting algorithm myself
    #In this case, we dont use the value to sort, but the weight of the items and we sort them in ascending order
    
    # We go through the sorted items and add them to the knapsack if they fit
    total_value = 0
    total_weight = 0
    chosen = []

    for it in sorted_items: #This part takes the sorted items and choses the ones that fit
        if total_weight + it.weight <= capacity:
            chosen.append(it)
            total_weight += it.weight
            total_value += it.value

    return chosen, total_value, total_weight


if __name__ == "__main__":
    file = input("Input text file: ").strip() #Aking for the file name
    items, capacity = file_reading(file)

    chosen, total_value, total_weight = greedy(items, capacity) #We call the greedy function to get the chosen items, total value and total weight

    print(f"Total value:  {total_value}")
    print(f"Total weight: {total_weight}")