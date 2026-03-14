import streamlit as st
st.markdown("""
<style>

/* Full page background */
.stApp {
    background: linear-gradient(
        135deg,
        #fff9c4,
        #c8e6c9,
        #bbdefb
    );
}

/* Hero banner */
.hero {
    padding:30px;
    border-radius:18px;
    background: linear-gradient(90deg,#43a047,#66bb6a);
    color:white;
    text-align:center;
    margin-bottom:20px;
}

/* Cards */
.card {
    background: linear-gradient(145deg,#ffffff,#f1f8e9);
    padding:20px;
    border-radius:15px;
    box-shadow:0px 6px 15px rgba(0,0,0,0.1);
}

/* Price */
.price{
    color:#ff5722;
    font-size:22px;
    font-weight:bold;
}

/* Store text */
.store{
    color:#444;
}

/* Buttons */
.stButton>button{
    background: linear-gradient(90deg,#ff7043,#ffa726);
    color:white;
    border:none;
    border-radius:10px;
    font-weight:bold;
}

.stButton>button:hover{
    background: linear-gradient(90deg,#ff5722,#fb8c00);
}

</style>
""", unsafe_allow_html=True)


# ---------- THEME ----------
st.markdown("""
<style>

.main {
    background-color:black;
}

.card {
    background:white;
    padding:20px;
    border-radius:12px;
    box-shadow:0px 3px 10px rgba(0,0,0,0.08);
    margin-bottom:10px;
}

.price{
    color:#4CAF50;
    font-size:18px;
    font-weight:bold;
}

.stButton>button{
    background:#4CAF50;
    color:white;
    border-radius:8px;
}

</style>
""", unsafe_allow_html=True)


# ---------- LOGIN CHECK ----------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()


# ---------- TITLE ----------
st.title("🛒 Your Cart")


# ---------- CART ----------
if "cart" not in st.session_state:
    st.session_state.cart = {}


if len(st.session_state.cart) == 0:
    st.info("Your cart is empty")
    st.stop()


total = 0


for item in st.session_state.cart:

    price = st.session_state.cart[item]["price"]
    qty = st.session_state.cart[item]["qty"]

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    col1, col2 = st.columns([3,1])

    with col1:
        st.markdown(f"### {item}")
        st.write(f"Quantity: {qty}")

    with col2:
        st.markdown(f"<div class='price'>₹{price * qty}</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    total += price * qty


# ---------- TOTAL ----------
st.write("")
st.markdown(f"## Total Amount: ₹{total}")


# ---------- CHECKOUT BUTTON ----------
if st.button("Proceed to Checkout"):
    st.switch_page("pages/Checkout.py")