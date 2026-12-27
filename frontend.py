import streamlit as st
import json
import os
import uuid
from datetime import date, datetime

# ---------------- CONFIG ----------------

st.set_page_config(
    page_title="Campus Connect",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA_FILE = "campus_data.json"
UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

# ---------------- DATA ----------------

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return []
    return []

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

if "items" not in st.session_state:
    st.session_state["items"] = load_data()

if "page" not in st.session_state:
    st.session_state.page = "Home"

def navigate(page):
    st.session_state.page = page

def add_item(item):
    st.session_state["items"].insert(0, item)
    save_data(st.session_state["items"])

# ---------------- CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f5f8ff;
}

[data-testid="stSidebar"] {
    background: #102b5c;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] .stButton button {
    background: #234477;
    color: white;
    border: none;
    border-radius: 10px;
    text-align: left;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: #3b65a0;
    color: white;
}

.hero {
    background: linear-gradient(120deg, #163b80, #3479d7);
    padding: 48px 38px;
    border-radius: 24px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    color: white;
}

.hero p {
    font-size: 17px;
    color: #e3edff;
}

.tag {
    display: inline-block;
    padding: 7px 13px;
    background: #dceaff;
    color: #174b99;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 12px;
}

.stat-card {
    background: white;
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #e5edfa;
    box-shadow: 0 5px 20px rgba(20, 50, 100, 0.04);
}

.stat-number {
    font-size: 30px;
    font-weight: 800;
    color: #174b99;
}

.stat-label {
    color: #66758d;
    font-size: 14px;
}

.item-card {
    background: white;
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #e5edfa;
    margin-bottom: 16px;
}

.section-title {
    color: #17376e;
    font-size: 27px;
    font-weight: 750;
}

.small-text {
    color: #66758d;
    font-size: 14px;
}

div.stButton > button[kind="primary"] {
    background: #2463c5;
    border-radius: 11px;
    border: none;
    font-weight: 600;
}

div.stButton > button {
    border-radius: 11px;
}

div[data-testid="stForm"] {
    background: white;
    border: 1px solid #e2eafa;
    padding: 25px;
    border-radius: 18px;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("# 🎓 Campus Connect")
    st.markdown("### Lost & Found Portal")
    st.caption("Connecting students with their belongings")

    st.divider()

    pages = [
        ("🏠", "Home"),
        ("🔍", "Lost Items"),
        ("🎒", "Found Items"),
        ("📝", "Report Lost"),
        ("📦", "Report Found"),
        ("📋", "My Reports"),
        ("ℹ️", "About")
    ]

    for icon, page in pages:
        if st.button(
            f"{icon}  {page}",
            key=f"nav_{page}",
            use_container_width=True
        ):
            navigate(page)

    st.divider()
    st.caption("Made with ❤️ for campus students")

# ---------------- HELPERS ----------------

items = st.session_state.get("items", [])
if callable(items):
    items = []

lost_items = [i for i in items if i.get("type") == "Lost"]
found_items = [i for i in items if i.get("type") == "Found"]

def item_card(item):
    status = item.get("type", "Lost")
    color = "#c0392b" if status == "Lost" else "#16804a"

    st.markdown(f"""
    <div class="item-card">
        <span class="tag" style="color:{color}">
            {status} Item
        </span>
        <h3 style="color:#17376e;margin-top:8px">
            {item.get("name", "Unnamed item")}
        </h3>
        <p class="small-text">
            📍 {item.get("location", "Unknown location")}
            &nbsp; | &nbsp;
            📅 {item.get("date", "Unknown date")}
        </p>
        <p>{item.get("description", "")}</p>
        <p class="small-text">
            Category: {item.get("category", "Other")}
        </p>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("View contact information"):
        st.write("**Contact person:**", item.get("person", ""))
        st.write("**Email / Phone:**", item.get("contact", ""))
        if item.get("image") and os.path.exists(item["image"]):
            st.image(item["image"], width=250)

def report_form(item_type):
    is_lost = item_type == "Lost"

    st.markdown(
        f'<div class="section-title">{"Report a Lost Item" if is_lost else "Report a Found Item"}</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Tell us about the item so the campus community can help."
    )

    with st.form(f"form_{item_type}", clear_on_submit=True):
        name = st.text_input(
            "Item Name *",
            placeholder="e.g. Black wallet, blue backpack"
        )

        category = st.selectbox(
            "Category *",
            [
                "Electronics",
                "Books & Notes",
                "Bags",
                "ID Cards",
                "Wallets",
                "Keys",
                "Clothing",
                "Accessories",
                "Other"
            ]
        )

        location = st.text_input(
            "Location *",
            placeholder="e.g. Library, Room 204, Cafeteria"
        )

        item_date = st.date_input(
            "Date",
            value=date.today()
        )

        description = st.text_area(
            "Description *",
            placeholder="Describe the item, its color, brand, or identifying features..."
        )

        person = st.text_input(
            "Your Name *",
            placeholder="Enter your name"
        )

        contact = st.text_input(
            "Contact Email or Phone *",
            placeholder="How can someone reach you?"
        )

        uploaded_file = st.file_uploader(
            "Upload Item Photo (Optional)",
            type=["jpg", "jpeg", "png"]
        )

        submitted = st.form_submit_button(
            "Submit Report",
            type="primary",
            use_container_width=True
        )

        if submitted:
            if not all([
                name.strip(),
                location.strip(),
                description.strip(),
                person.strip(),
                contact.strip()
            ]):
                st.error("Please fill in all required fields.")
            else:
                image_path = ""

                if uploaded_file:
                    image_name = f"{uuid.uuid4().hex}_{uploaded_file.name}"
                    image_path = os.path.join(UPLOAD_DIR, image_name)

                    with open(image_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())

                new_item = {
                    "id": str(uuid.uuid4()),
                    "type": item_type,
                    "name": name.strip(),
                    "category": category,
                    "location": location.strip(),
                    "date": str(item_date),
                    "description": description.strip(),
                    "person": person.strip(),
                    "contact": contact.strip(),
                    "image": image_path,
                    "created": datetime.now().isoformat()
                }

                add_item(new_item)
                st.success("Your report has been submitted successfully!")
                st.balloons()

# ---------------- HOME ----------------

page = st.session_state.page

if page == "Home":

    st.markdown("""
    <div class="hero">
        <span class="tag">YOUR CAMPUS • YOUR COMMUNITY</span>
        <h1>Lost something?<br>Let's find it together.</h1>
        <p>
        Campus Connect helps students report lost belongings
        and reunite found items with their owners.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{len(lost_items)}</div>
            <div class="stat-label">Lost Items Reported</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{len(found_items)}</div>
            <div class="stat-label">Found Items Reported</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{len(items)}</div>
            <div class="stat-label">Total Reports</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown(
        '<div class="section-title">What would you like to do?</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="item-card">
            <h2>🔎 Lost Something?</h2>
            <p>Report your missing belongings and let others help you find them.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Report Lost Item →", type="primary", use_container_width=True):
            navigate("Report Lost")
            st.rerun()

    with col2:
        st.markdown("""
        <div class="item-card">
            <h2>🎒 Found Something?</h2>
            <p>Help someone recover their belongings by reporting what you found.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Report Found Item →", type="primary", use_container_width=True):
            navigate("Report Found")
            st.rerun()

    st.write("")
    st.markdown(
        '<div class="section-title">Recently Reported Items</div>',
        unsafe_allow_html=True
    )

    if items:
        for item in items[:4]:
            item_card(item)
    else:
        st.info("No reports yet. Be the first to submit one!")

# ---------------- LOST ITEMS ----------------

elif page == "Lost Items":

    st.markdown('<div class="section-title">🔍 Lost Items</div>',
                unsafe_allow_html=True)

    st.write("Browse items reported missing around campus.")

    search = st.text_input("Search Lost Items", placeholder="Search item name or location")

    category = st.selectbox(
        "Filter by Category",
        ["All", "Electronics", "Books & Notes", "Bags", "ID Cards",
         "Wallets", "Keys", "Clothing", "Accessories", "Other"]
    )

    filtered = lost_items

    if search:
        filtered = [
            i for i in filtered
            if search.lower() in i.get("name", "").lower()
            or search.lower() in i.get("location", "").lower()
            or search.lower() in i.get("description", "").lower()
        ]

    if category != "All":
        filtered = [i for i in filtered if i.get("category") == category]

    if filtered:
        for item in filtered:
            item_card(item)
    else:
        st.info("No matching lost items found.")

# ---------------- FOUND ITEMS ----------------

elif page == "Found Items":

    st.markdown('<div class="section-title">🎒 Found Items</div>',
                unsafe_allow_html=True)

    st.write("Explore items found by students around campus.")

    search = st.text_input("Search Found Items", placeholder="Search item name or location")

    category = st.selectbox(
        "Filter by Category",
        ["All", "Electronics", "Books & Notes", "Bags", "ID Cards",
         "Wallets", "Keys", "Clothing", "Accessories", "Other"]
    )

    filtered = found_items

    if search:
        filtered = [
            i for i in filtered
            if search.lower() in i.get("name", "").lower()
            or search.lower() in i.get("location", "").lower()
            or search.lower() in i.get("description", "").lower()
        ]

    if category != "All":
        filtered = [i for i in filtered if i.get("category") == category]

    if filtered:
        for item in filtered:
            item_card(item)
    else:
        st.info("No matching found items available.")

# ---------------- REPORT FORMS ----------------

elif page == "Report Lost":
    report_form("Lost")

elif page == "Report Found":
    report_form("Found")

# ---------------- MY REPORTS ----------------

elif page == "My Reports":

    st.markdown('<div class="section-title">📋 Campus Reports</div>',
                unsafe_allow_html=True)

    st.write("Browse all submitted reports.")

    if items:
        for item in items:
            item_card(item)
    else:
        st.info("No reports have been submitted yet.")

# ---------------- ABOUT ----------------

elif page == "About":

    st.markdown('<div class="section-title">ℹ️ About Campus Connect</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="item-card">
        <h2 style="color:#17376e">🎓 Campus Connect</h2>
        <p>
        Campus Connect is a student-focused Lost and Found
        Management System designed to help college students
        reconnect with their missing belongings.
        </p>
        <h3>Our Mission</h3>
        <p>
        To build a helpful campus community where lost
        belongings can be reported, discovered, and returned.
        </p>
        <h3>Technologies</h3>
        <p>Python • Streamlit • JSON • HTML • CSS</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.markdown("""
<div style="text-align:center;color:#718096;padding:10px">
    🎓 Campus Connect | Made for Campus Community<br>
    Lost & Found Management System
</div>
""", unsafe_allow_html=True)