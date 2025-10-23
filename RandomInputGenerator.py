import random
import os #This lib is jus to gt the path of the script and save the .txt file there

#Class example : 1000000 items, Vmin = 500, Vmax = 900, Wmin = 100, Wmax = 400
def generate_random_items(n, filename="items.txt", value_min=10, value_max=200, weight_min=1, weight_max=100): #Random item generator function
    
    if value_min > value_max:
        raise ValueError("value_min must be <= value_max")
    if weight_min > weight_max:
        raise ValueError("weight_min must be <= weight_max")

    items = []
    
    for i in range(1, n + 1): #Appending cicle
        name = str(i) 
        value = random.randint(value_min, value_max)
        weight = random.randint(weight_min, weight_max)
        items.append((name, value, weight))

    #Formula shown in class to get a reasonable capacity
    capacity = int(n * ((weight_min + weight_max) / 2) * 0.3)

    #Saving the file in the same directory as the script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, filename)

    with open(file_path, "w") as file:
        file.write(f"{n},{capacity},\n") #Writing the capacity line first, this was the other issue you remarked
        for name, value, weight in items:
            file.write(f"{name},{value},{weight}\n")
        

    print(f"{n} random items saved to {file_path} with capacity = {capacity}")


if __name__ == "__main__": #Main function to ask the user for parameters
    n = int(input("Enter number of items to generate: "))
    
    def read_int(prompt, default):
        s = input(f"{prompt} (default {default}): ").strip()
        return int(s) if s else default

    vmin = read_int("Value min", 10)
    vmax = read_int("Value max", 200)
    wmin = read_int("Weight min", 1)
    wmax = read_int("Weight max", 100)

    #File name input with default value
    filename = input("Enter filename to save (default items.txt): ").strip()
    if not filename:
        filename = "items.txt"

    generate_random_items(n, filename=filename, value_min=vmin, value_max=vmax, weight_min=wmin, weight_max=wmax)
