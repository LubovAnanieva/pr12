import json

with open('products.txt', 'r', encoding= 'utf-8') as f:
    data = json.load(f)
    products_list = data['products']
    for product in products_list:
        name = product['name']
        price = product['price']
        available = product['available']
        weight = product['weight']
        print(f'Название: {name}')
        print(f'Цена: {price}')
        print(f'Вес: {weight}')
        if available:
            print('В наличии\n')
        else:
            print('Нет в наличии!\n')
