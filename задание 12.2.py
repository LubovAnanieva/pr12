import json

with open('products.txt', 'r', encoding= 'utf-8') as f:
    data = json.load(f)
    products_list = data['products']
    name = input("Название продукта: ")
    price = int(input("Цена: "))
    weight = int(input("Вес: "))
    available = input("Есть в наличии (да/нет): ")
    products_list.append({
        "name": name,
        "price": price,
        "available": available,
        "weight": weight
    })

    with open('products.json', 'w', encoding='utf-8') as f:
        json.dump(data, f)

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