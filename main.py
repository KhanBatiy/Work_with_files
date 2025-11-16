'''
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


def get_shop_list_by_dishes(dishes, person_count):
    products = {}
    for dish in dishes:
        if dish in cook_book:
            for ingredient in cook_book[dish]:
                product = ingredient['ingredient_name']
                quantity = int(ingredient['quantity']) * person_count
                if product in products:
                    products[product]['quantity'] += quantity
                else:
                    products[product] = {
                        'measure': ingredient['measure'],
                        'quantity': quantity
                        }
    return dict(sorted(products.items()))


print(get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2))'''
import os


txt_files = [f for f in os.listdir('txt_files') if f.endswith('.txt')]
data = []
for file in txt_files:
    with open(os.path.join('txt_files', file), encoding='utf-8') as f:
        text = f.read()
        lines = text.splitlines()
        data.append({
            'filename': file,
            'length': len(lines),
            'content': text})
sorted_data = sorted(data, key=lambda x: x['length'])
with open('final.txt', 'w', encoding='utf-8') as out:
    for file in sorted_data:
        out.write(f"{file['filename']}\n")
        out.write(f"{file['length']}\n")
        out.write(f"{file['content']}\n")
