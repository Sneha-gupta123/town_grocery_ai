import streamlit as st
from auth import login, signup
from database import create_table

# ---------- PAGE CONFIG ----------

st.set_page_config(page_title="Town Grocery AI", layout="wide")

# ---------- STYLE ----------

st.markdown("""

<style>
/* Page background */
.stApp {
    background: linear-gradient(135deg,#fff9c4,#c8e6c9,#bbdefb);
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#43a047,#66bb6a,#81c784);
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: white;
}

/* Sidebar selected page */
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background-color: rgba(255,255,255,0.2);
    border-radius: 10px;
}

/* Sidebar hover */
[data-testid="stSidebarNav"] a:hover {
    background-color: rgba(255,255,255,0.15);
    border-radius: 10px;
}

/* Hero banner */
.hero {
    padding: 30px;
    border-radius: 18px;
    background: linear-gradient(90deg,#43a047,#66bb6a);
    color: white;
    text-align: center;
    margin-bottom: 20px;
}
</style>

""", unsafe_allow_html=True)

# ---------- DATABASE ----------

create_table()

# ---------- SESSION STATE ----------

if "logged_in" not in st.session_state:
 st.session_state.logged_in = False

# ---------- LOGIN PAGE ----------

if not st.session_state.logged_in:
 st.title("🔐 Login / Signup")
tab1, tab2 = st.tabs(["Login", "Signup"])

with tab1:
    login()

with tab2:
    signup()

st.stop()
st.sidebar.write("👤 Logged in as:", st.session_state.username)

if st.sidebar.button("Logout"):
 st.session_state.logged_in = False
st.rerun()

# ---------- HERO ----------

st.markdown("""

<div class="hero">
<h1>🛒 Town Grocery AI</h1>
<p>Smart grocery shopping powered by AI</p>
</div>
""", unsafe_allow_html=True)

# ---------- HOME ----------

st.write(f"Welcome **{st.session_state.username}** 👋")

st.markdown("""

### Navigate through the app

🔍 **Search** → Find grocery products using AI search
🛒 **Cart** → View items added to your cart
🧾 **Checkout** → Complete your order

Use the sidebar pages to open these sections.
""")
