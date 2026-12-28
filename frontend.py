import streamlit as st
import json
import os
import uuid
import html
import textwrap
from datetime import date, datetime

# =====================================================
# 1. CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Campus Connect | Lost & Found",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_FILE = "campus_data.json"
UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


# =====================================================
# 2. DATA MANAGEMENT
# =====================================================

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


if "items" not in st.session_state:
    st.session_state["items"] = load_data()

if "page" not in st.session_state:
    st.session_state["page"] = "Home"


def navigate(page):
    st.session_state["page"] = page


def add_item(item):
    st.session_state["items"].insert(0, item)
    save_data(st.session_state["items"])


def render_html(markup: str):
    st.markdown(textwrap.dedent(markup).strip(), unsafe_allow_html=True)


def safe(value):
    return html.escape(str(value or ""))


# =====================================================
# 3. CUSTOM CSS DESIGN
# =====================================================

render_html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f3f6ff;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #102b5c 0%, #174b99 100%);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] .stButton button {
    background: rgba(255, 255, 255, 0.12);
    color: white;
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 12px;
    padding: 12px;
    font-weight: 600;
    text-align: left;
    transition: 0.3s;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: #3479d7;
    transform: translateX(4px);
}

/* HERO SECTION */
.hero {
    background: linear-gradient(120deg, #102b5c, #3479d7);
    padding: 55px 40px;
    border-radius: 25px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 10px 30px rgba(30, 70, 150, 0.15);
}

.hero h1 {
    font-size: 43px;
    font-weight: 800;
    color: white;
    line-height: 1.2;
}

.hero p {
    font-size: 17px;
    color: #e3edff;
    max-width: 750px;
}

.hero-tag {
    display: inline-block;
    background: rgba(255, 255, 255, 0.2);
    padding: 8px 15px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 700;
}

/* STATISTICS */
.stat-card {
    background: white;
    padding: 25px;
    border-radius: 19px;
    border: 1px solid #e5edfa;
    box-shadow: 0 5px 20px rgba(20, 50, 100, 0.06);
    transition: 0.3s;
    min-height: 145px;
}

.stat-card:hover {
    transform: translateY(-5px);
}

.stat-number {
    font-size: 34px;
    font-weight: 800;
}

.stat-label {
    color: #64748b;
    font-size: 14px;
    font-weight: 600;
}

.stat-icon {
    font-size: 30px;
    margin-bottom: 10px;
}

/* LOST & FOUND PANELS */
.lost-box {
    background: linear-gradient(135deg, #fff1f2, #ffe4e6);
    border: 1px solid #fecdd3;
    padding: 27px;
    border-radius: 20px;
    margin-bottom: 15px;
    min-height: 240px;
}

.lost-box h2 {
    color: #dc2626;
}

.found-box {
    background: linear-gradient(135deg, #ecfdf5, #dcfce7);
    border: 1px solid #bbf7d0;
    padding: 27px;
    border-radius: 20px;
    margin-bottom: 15px;
    min-height: 240px;
}

.found-box h2 {
    color: #15803d;
}

/* ITEM CARDS */
.item-card {
    background: white;
    padding: 23px;
    border-radius: 18px;
    border: 1px solid #e5edfa;
    margin-bottom: 17px;
    box-shadow: 0 5px 18px rgba(20, 50, 100, 0.05);
}

.lost-tag {
    display: inline-block;
    background: #fee2e2;
    color: #dc2626;
    padding: 7px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
}

.found-tag {
    display: inline-block;
    background: #dcfce7;
    color: #15803d;
    padding: 7px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
}

/* SECTION HEADINGS */
.section-title {
    color: #17376e;
    font-size: 28px;
    font-weight: 800;
    margin-bottom: 12px;
}

.small-text {
    color: #64748b;
    font-size: 14px;
}

.banner-lost {
    background: #fee2e2;
    padding: 15px;
    border-radius: 12px;
    color: #991b1b;
    margin-bottom: 15px;
}

.banner-found {
    background: #dcfce7;
    padding: 15px;
    border-radius: 12px;
    color: #166534;
    margin-bottom: 15px;
}

.community-banner {
    background: linear-gradient(120deg, #dbeafe, #ede9fe);
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    margin-top: 25px;
}

.app-footer {
    text-align: center;
    color: #718096;
    padding: 15px;
}

/* BUTTONS */
div.stButton > button {
    border-radius: 12px;
    font-weight: 650;
    padding: 10px;
    transition: 0.3s;
}

div.stButton > button:hover {
    transform: translateY(-2px);
}

div.stButton > button[kind="primary"] {
    background: #2463c5;
    color: white;
    border: none;
}

/* FORMS */
div[data-testid="stForm"] {
    background: white;
    border: 1px solid #e2eafa;
    padding: 25px;
    border-radius: 20px;
}

/* INPUTS */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

/* HIDE STREAMLIT FOOTER */
footer {
    visibility: hidden;
}
</style>
""")


# =====================================================
# 4. SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:
    st.markdown("# 🎓 Campus Connect")
    st.markdown("### Lost & Found Portal")
    st.caption("Connecting students with their belongings ❤️")
    st.divider()

    pages = [
        ("🏠", "Home"),
        ("🔴", "Lost Items"),
        ("🟢", "Found Items"),
        ("📢", "Report Lost"),
        ("📦", "Report Found"),
        ("📋", "My Reports"),
        ("🎓", "About"),
    ]

    for icon, page_name in pages:
        if st.button(
            f"{icon}  {page_name}",
            key=f"nav_{page_name}",
            use_container_width=True,
        ):
            navigate(page_name)
            st.rerun()

    st.divider()
    st.markdown("### 💙 Our Community")
    st.caption("Helping students find what matters!")
    st.caption("Made with ❤️ for campus students")


# =====================================================
# 5. HELPER FUNCTIONS
# =====================================================

items = st.session_state.get("items", [])
if not isinstance(items, list):
    items = []

lost_items = [item for item in items if item.get("type") == "Lost"]
found_items = [item for item in items if item.get("type") == "Found"]


def item_card(item):
    status = item.get("type", "Lost")
    if status == "Lost":
        tag = '<span class="lost-tag">🔴 LOST ITEM</span>'
        icon = "🔍"
    else:
        tag = '<span class="found-tag">🟢 FOUND ITEM</span>'
        icon = "🎒"

    name = safe(item.get("name", "Unnamed item"))
    location = safe(item.get("location", "Unknown"))
    item_date = safe(item.get("date", "Unknown"))
    description = safe(item.get("description", ""))
    category = safe(item.get("category", "Other"))

    render_html(f"""
    <div class="item-card">
        {tag}
        <h2 style="color:#17376e;margin-top:15px">{icon} {name}</h2>
        <p class="small-text">📍 <b>Location:</b> {location}</p>
        <p class="small-text">📅 <b>Date:</b> {item_date}</p>
        <p>{description}</p>
        <p class="small-text">🏷️ <b>Category:</b> {category}</p>
    </div>
    """)

    image_path = item.get("image", "")
    if image_path and os.path.isfile(image_path):
        st.image(image_path, caption=name, width=280)

    with st.expander("👤 View Contact Information"):
        st.write("**Contact Person:**", item.get("person", ""))
        st.write("**Email / Phone:**", item.get("contact", ""))


# =====================================================
# 6. REPORT LOST / FOUND FORM
# =====================================================

def report_form(item_type):
    is_lost = item_type == "Lost"

    if is_lost:
        render_html('<div class="section-title">🔴 Report a Lost Item</div>')
        st.info(
            "Tell us about your missing belongings. "
            "The campus community will help you find them!"
        )
    else:
        render_html('<div class="section-title">🟢 Report a Found Item</div>')
        st.success("Thank you for helping someone recover their belongings!")

    with st.form(f"form_{item_type}", clear_on_submit=True):
        name = st.text_input(
            "Item Name *",
            placeholder="e.g. Black wallet, blue backpack",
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
                "Other",
            ],
        )
        location = st.text_input(
            "Location *",
            placeholder="e.g. Library, Room 204, Cafeteria",
        )
        item_date = st.date_input("Date", value=date.today())
        description = st.text_area(
            "Description *",
            placeholder="Describe the item, its colour, brand or identifying features...",
        )
        person = st.text_input("Your Name *", placeholder="Enter your name")
        contact = st.text_input(
            "Contact Email or Phone *",
            placeholder="How can someone reach you?",
        )
        uploaded_file = st.file_uploader(
            "Upload Item Photo (Optional)",
            type=["jpg", "jpeg", "png"],
        )

        submitted = st.form_submit_button(
            "🚀 Submit Report",
            type="primary",
            use_container_width=True,
        )

        if submitted:
            if not all([
                name.strip(),
                location.strip(),
                description.strip(),
                person.strip(),
                contact.strip(),
            ]):
                st.error("⚠️ Please fill in all required fields.")
            else:
                image_path = ""
                if uploaded_file:
                    image_extension = os.path.splitext(uploaded_file.name)[1].lower()
                    image_name = f"{uuid.uuid4().hex}{image_extension}"
                    image_path = os.path.join(UPLOAD_DIR, image_name)
                    with open(image_path, "wb") as file:
                        file.write(uploaded_file.getbuffer())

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
                    "created": datetime.now().isoformat(),
                }

                add_item(new_item)
                st.success("🎉 Your report has been submitted successfully!")
                st.balloons()


# =====================================================
# 7. PAGES
# =====================================================

page = st.session_state.page

if page == "Home":
    render_html("""
    <div class="hero">
        <span class="hero-tag">🎓 YOUR CAMPUS • YOUR COMMUNITY</span>
        <h1>Lost Something?<br>Let's Find It Together! 🔎</h1>
        <p>
            Welcome to Campus Connect – your campus Lost &amp; Found community.
            Report missing belongings, discover found items and reconnect with what matters!
        </p>
        <h3>💙 Helping Students, One Item at a Time!</h3>
    </div>
    """)

    render_html('<div class="section-title">📊 Campus Overview</div>')

    c1, c2, c3 = st.columns(3)
    with c1:
        render_html(f"""
        <div class="stat-card">
            <div class="stat-icon">🔴 🔍</div>
            <div class="stat-number" style="color:#dc2626">{len(lost_items)}</div>
            <div class="stat-label">Lost Items Reported</div>
        </div>
        """)
    with c2:
        render_html(f"""
        <div class="stat-card">
            <div class="stat-icon">🟢 🎒</div>
            <div class="stat-number" style="color:#16a34a">{len(found_items)}</div>
            <div class="stat-label">Found Items Reported</div>
        </div>
        """)
    with c3:
        render_html(f"""
        <div class="stat-card">
            <div class="stat-icon">💙 📋</div>
            <div class="stat-number" style="color:#2563eb">{len(items)}</div>
            <div class="stat-label">Total Reports</div>
        </div>
        """)

    st.write("")
    st.write("")

    render_html('<div class="section-title">✨ What Would You Like To Do?</div>')

    col1, col2 = st.columns(2)
    with col1:
        render_html("""
        <div class="lost-box">
            <h2>🔴 🔍 Lost Something?</h2>
            <h3 style="color:#991b1b">Don't Worry!</h3>
            <p style="color:#7f1d1d">
                Missing your wallet, phone, ID card, books or other belongings?
                Report your lost item here.
            </p>
            <h1>👜 📱 🔑 👓</h1>
        </div>
        """)
        if st.button("🔴 Report Lost Item", type="primary", use_container_width=True):
            navigate("Report Lost")
            st.rerun()
        if st.button("🔍 Browse Lost Items", use_container_width=True):
            navigate("Lost Items")
            st.rerun()

    with col2:
        render_html("""
        <div class="found-box">
            <h2>🟢 🎒 Found Something?</h2>
            <h3 style="color:#166534">Be Someone's Hero!</h3>
            <p style="color:#14532d">
                Found something on campus? Help its owner recover their valuable belongings.
            </p>
            <h1>📚 💻 🎧 🗝️</h1>
        </div>
        """)
        if st.button("🟢 Report Found Item", type="primary", use_container_width=True):
            navigate("Report Found")
            st.rerun()
        if st.button("🎒 Browse Found Items", use_container_width=True):
            navigate("Found Items")
            st.rerun()

    st.write("")
    st.write("")

    render_html('<div class="section-title">🕒 Recently Reported Items</div>')
    st.caption("Check out the latest campus Lost & Found reports.")

    if items:
        for item in items[:4]:
            item_card(item)
    else:
        st.info("🎉 No reports yet! Be the first to help your campus community.")

    render_html("""
    <div class="community-banner">
        <h2 style="color:#17376e">💙 Together We Make Campus Better!</h2>
        <p style="color:#475569">
            Every small effort can make a big difference. Help someone find what they have lost!
        </p>
        <h2>🎓 🔍 🎒 ❤️</h2>
    </div>
    """)

elif page == "Lost Items":
    render_html('<div class="section-title">🔴 🔍 Lost Items</div>')
    st.write("Browse belongings reported missing around campus.")
    render_html("""
    <div class="banner-lost">
        🔴 <b>Lost something?</b> Search below and see if someone has found it.
    </div>
    """)

    search = st.text_input(
        "🔎 Search Lost Items",
        placeholder="Search item name, location or description...",
    )
    category = st.selectbox(
        "🏷️ Filter by Category",
        [
            "All",
            "Electronics",
            "Books & Notes",
            "Bags",
            "ID Cards",
            "Wallets",
            "Keys",
            "Clothing",
            "Accessories",
            "Other",
        ],
        key="lost_category",
    )

    filtered = lost_items
    if search:
        search_lower = search.lower()
        filtered = [
            item for item in filtered
            if search_lower in item.get("name", "").lower()
            or search_lower in item.get("location", "").lower()
            or search_lower in item.get("description", "").lower()
        ]
    if category != "All":
        filtered = [item for item in filtered if item.get("category") == category]

    st.caption(f"🔴 {len(filtered)} lost item(s) found")
    if filtered:
        for item in filtered:
            item_card(item)
    else:
        st.info("🔍 No matching lost items found. Try another search or category.")

elif page == "Found Items":
    render_html('<div class="section-title">🟢 🎒 Found Items</div>')
    st.write("Explore belongings found by students around campus.")
    render_html("""
    <div class="banner-found">
        🟢 <b>Looking for something?</b> Search through items found on campus.
    </div>
    """)

    search = st.text_input(
        "🔎 Search Found Items",
        placeholder="Search item name, location or description...",
    )
    category = st.selectbox(
        "🏷️ Filter by Category",
        [
            "All",
            "Electronics",
            "Books & Notes",
            "Bags",
            "ID Cards",
            "Wallets",
            "Keys",
            "Clothing",
            "Accessories",
            "Other",
        ],
        key="found_category",
    )

    filtered = found_items
    if search:
        search_lower = search.lower()
        filtered = [
            item for item in filtered
            if search_lower in item.get("name", "").lower()
            or search_lower in item.get("location", "").lower()
            or search_lower in item.get("description", "").lower()
        ]
    if category != "All":
        filtered = [item for item in filtered if item.get("category") == category]

    st.caption(f"🟢 {len(filtered)} found item(s) available")
    if filtered:
        for item in filtered:
            item_card(item)
    else:
        st.info("🎒 No matching found items available.")

elif page == "Report Lost":
    report_form("Lost")

elif page == "Report Found":
    report_form("Found")

elif page == "My Reports":
    render_html('<div class="section-title">📋 Campus Reports</div>')
    st.write("Browse all Lost and Found reports submitted on campus.")

    c1, c2 = st.columns(2)
    with c1:
        st.metric("🔴 Lost Reports", len(lost_items))
    with c2:
        st.metric("🟢 Found Reports", len(found_items))

    st.divider()
    if items:
        for item in items:
            item_card(item)
    else:
        st.info("📭 No reports have been submitted yet.")

elif page == "About":
    render_html('<div class="section-title">🎓 About Campus Connect</div>')
    render_html("""
    <div class="item-card">
        <h2 style="color:#17376e">🎓 Campus Connect</h2>
        <p>
            Campus Connect is a student-focused Lost and Found Management System
            designed to help college students reconnect with their missing belongings.
        </p>
        <h3 style="color:#2563eb">🎯 Our Mission</h3>
        <p>
            To build a helpful campus community where lost belongings can be reported,
            discovered and returned.
        </p>
        <h3 style="color:#dc2626">🔴 Lost Items</h3>
        <p>Students can report their missing belongings and search for them.</p>
        <h3 style="color:#16a34a">🟢 Found Items</h3>
        <p>Students can report items they have found and help their owners recover them.</p>
        <h3 style="color:#2563eb">💻 Technologies Used</h3>
        <p>Python • Streamlit • JSON • HTML • CSS</p>
    </div>
    """)
    st.success("💙 Together, we make our campus a better place!")


# =====================================================
# 8. FOOTER
# =====================================================

st.divider()
render_html("""
<div class="app-footer">
    <h3 style="color:#17376e">🎓 Campus Connect</h3>
    <p>Lost &amp; Found Management System</p>
    <p>🔴 Lost • 🟢 Found • 💙 Connected</p>
    <p>Made with ❤️ for Campus Community</p>
</div>
""")
