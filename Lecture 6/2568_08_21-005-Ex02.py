def update_inventory(inventory, item_name, quantity_sold):
    for i in range(len(inventory)):
        if inventory[i][0] == item_name:   
            old_qty = inventory[i][1]
            new_qty = max(0, old_qty - quantity_sold)
            inventory[i][1] = new_qty
            return new_qty

def calculate_total_value(inventory):
    total = 0
    for item_name, quantity, price in inventory:
        total += quantity * price
    return total

def find_most_expensive(inventory):
    if not inventory:
        return None
    
    max_item = inventory[0]
    for item in inventory:
        if item[2] > max_item[2]:
            max_item = item
    return [max_item[0], max_item[2]]

def add_item(inventory, item_name, quantity, price):
    for i in range(len(inventory)):
        if inventory[i][0] == item_name:
            inventory[i][1] += quantity  
            inventory[i][2] = price       
            return inventory

    inventory.append([item_name, quantity, price])
    return inventory


inventory = [
    ["Apple", 50, 0.75],
    ["Banana", 100, 0.50],
    ["Orange", 70, 0.80]
]

update_inventory(inventory, "Banana", 20)
total = calculate_total_value(inventory)
print(find_most_expensive(inventory))
add_item(inventory, "Eggs", 30, 0.25)
add_item(inventory, "Eggs", 20, 0.30)
print(inventory)