import streamlit as st
import pandas as pd
from vector_search import search_products

st.title("🔍 Search Groceries")

# search input

query = st.text_input("Search grocery items")

# default empty results

results = pd.DataFrame()

# run search when user types

if query:
 results = search_products(query)

# show results only if data exists

if not results.empty:

    cols = st.columns(3)

    for i, (_, row) in enumerate(results.iterrows()):
        cols = st.columns(3)

for i, (_, row) in enumerate(results.iterrows()):

    with cols[i % 3]:

        st.image(
            "https://cdn-icons-png.flaticon.com/512/3724/3724724.png",
            width=120
        )

        st.subheader(row["product"])

        st.write("Store:", row["store"])

        st.write("₹", row["price"])

        if st.button("Add to Cart", key=f"cart_{i}"):

            if "cart" not in st.session_state:
                st.session_state.cart = {}

            product = row["product"]

            if product not in st.session_state.cart:

                st.session_state.cart[product] = {
                    "price": row["price"],
                    "qty": 1
                }

            else:

                st.session_state.cart[product]["qty"] += 1

            st.success(f"{product} added to cart")
