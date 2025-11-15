
lst = ['ingredient_name', 'quantity', 'measure']
cook_book = {}

with open("recipes.txt", encoding='utf-8') as file:
    while True:
        dish_name = file.readline().strip()
        if not dish_name:
            break
        count = int(file.readline().strip())
        ingr = []
        for _ in range(count):
            line = file.readline().strip()
            if not line:
                break
            parts = [part.strip() for part in line.split('|')]
            ingr.append(dict(zip(lst, parts)))
        cook_book[dish_name] = ingr
        if not file.readline():
            break

print(cook_book)
