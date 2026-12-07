# File open closing reading
# f = open('workfile', 'w')
# f.read() [Reads the whole file]
# f.close()

# Use 'with' for properly closing file even if errors occur
with open("workfile", "r+") as f:
    # read_data = f.readline()
    # print(read_data)

    for line in f:
        print(line, end="")
    f.write("No I am just adding\n")
    print(f.read())

import json

items = dict(lamp=10, clock=3, batteries=1, bulb=1, stove=13)

with open("itemsForSell", "w") as f:
    json.dump(items, f)

try:
    with open("unknownFile", "r") as f:
        f.read()
except FileNotFoundError:
    print("The file you are trying to access doesn't exist")


try:
    with open("itemsForSell", "r") as f:
        sellingThese = json.load(f)
        totalPrice = 0
        mostExpensiveItem = ["None", 0]
        itemsCostingOver10dollars = 0
        for item in sellingThese:
            totalPrice += sellingThese[item]
            if mostExpensiveItem[1] < sellingThese[item]:
                mostExpensiveItem[0] = item
                mostExpensiveItem[1] = sellingThese[item]
            if sellingThese[item] > 10:
                itemsCostingOver10dollars += 1
        print(
            "Total Price is {}$\nMost Expensive Item is {} sold for {}$\n{} items costing over 10 dollars".format(
                totalPrice,
                mostExpensiveItem[0],
                mostExpensiveItem[1],
                itemsCostingOver10dollars,
            )
        )
except json.decoder.JSONDecodeError:
    print("The json file is incorrect")
