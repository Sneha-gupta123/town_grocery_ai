import pandas as pd

data = pd.read_csv("products.csv")

def search_products(query):

    query = query.lower()

    results = data[data["product"].str.lower().str.contains(query)]

    return results