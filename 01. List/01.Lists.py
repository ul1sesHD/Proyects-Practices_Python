inventory = ["twin bed", "twin bed", "headboard", "queen bed", "king bed", "dresser", "dresser", "table", "table", "nightstand", "nightstand", "king bed", "king bed", "twin bed", "twin bed", "sheets", "sheets", "pillow", "pillow"]

"""
First, how many items are in the warehouse?
"""
inventory_len = len(inventory)
print(inventory_len)

"""
Select the first element in inventory. Save it to a variable called first.
"""
first = inventory[1]

"""
3. Select the last element from inventory. Save it to a variable called last.
"""
last = inventory[-1]

"""
4. Select items from the inventory starting at index 2 and up to, but not including, index 6.
"""
inventory_2_6 = inventory[2:6]


first_3 = inventory[:3]

"""
6. How many 'twin bed's are in inventory? Save your answer to a variable called twin_beds.
"""
twin_beds = inventory.count("twin bed")

"""
7. Remove the 5th element in the inventory. Save the value to a variable called removed_item.
"""

removed_item = inventory.pop(4)

"""
8.
There was a new item added to our inventory called "19th Century Bed Frame".
"""

inventory.insert(10,"19th Century Bed Frame")

inventory.sort()

print(inventory)