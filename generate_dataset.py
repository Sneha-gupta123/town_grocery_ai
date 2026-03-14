import pandas as pd
import random

products = [
"Milk","Bread","Butter","Eggs","Cheese","Curd","Paneer",
"Rice","Wheat Flour","Oats","Poha","Dalia",
"Apple","Banana","Orange","Mango","Papaya","Grapes",
"Potato","Tomato","Onion","Carrot","Cabbage","Cauliflower",
"Spinach","Capsicum","Cucumber","Beans","Peas","Garlic",
"Cooking Oil","Mustard Oil","Sunflower Oil","Olive Oil",
"Sugar","Salt","Turmeric","Red Chilli Powder","Coriander Powder",
"Tea","Coffee","Green Tea","Biscuits","Cookies","Chocolate",
"Noodles","Pasta","Vermicelli","Cornflakes","Honey","Jam",
"Peanut Butter","Almonds","Cashews","Raisins","Walnuts",
"Soft Drink","Juice","Mineral Water","Energy Drink"
]

stores = [
"Reliance Fresh",
"BigBasket",
"City Mart",
"Local Store",
"Town Supermarket"
]

data = []

for product in products:

    for store in stores:

        price = random.randint(20,200)

        data.append({
            "product": product,
            "category": "Grocery",
            "price": price,
            "store": store,
            "image": "https://cdn-icons-png.flaticon.com/512/1046/1046784.png"
        })

df = pd.DataFrame(data)

df.to_csv("products.csv", index=False)

print("Dataset generated successfully")