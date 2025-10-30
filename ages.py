import streamlit as st

# ---- Page Config ----
st.set_page_config(page_title="User Age Group Selection", layout="wide")

# ---- User Data ----
users = [
    {"name": "Aarav", "age": 18, "gender": "Male", "age_group": "1-25"},
    {"name": "Priya", "age": 22, "gender": "Female", "age_group": "1-25"},
    {"name": "Rahul", "age": 24, "gender": "Male", "age_group": "1-25"},
    {"name": "Sneha", "age": 19, "gender": "Female", "age_group": "1-25"},
    {"name": "Kiran", "age": 25, "gender": "Male", "age_group": "1-25"},

    {"name": "Vikram", "age": 30, "gender": "Male", "age_group": "26-50"},
    {"name": "Meera", "age": 35, "gender": "Female", "age_group": "26-50"},
    {"name": "Raj", "age": 40, "gender": "Male", "age_group": "26-50"},
    {"name": "Pooja", "age": 45, "gender": "Female", "age_group": "26-50"},
    {"name": "Amit", "age": 50, "gender": "Male", "age_group": "26-50"},

    {"name": "Karthik", "age": 55, "gender": "Male", "age_group": "51-75"},
    {"name": "Anjali", "age": 60, "gender": "Female", "age_group": "51-75"},
    {"name": "Rajesh", "age": 65, "gender": "Male", "age_group": "51-75"},
    {"name": "Lakshmi", "age": 70, "gender": "Female", "age_group": "51-75"},
    {"name": "Sundar", "age": 75, "gender": "Male", "age_group": "51-75"},

    {"name": "Suresh", "age": 80, "gender": "Male", "age_group": "76-100"},
    {"name": "Kamala", "age": 85, "gender": "Female", "age_group": "76-100"},
    {"name": "Mohan", "age": 90, "gender": "Male", "age_group": "76-100"},
    {"name": "Leela", "age": 95, "gender": "Female", "age_group": "76-100"},
    {"name": "Raman", "age": 100, "gender": "Male", "age_group": "76-100"},
]

# ---- Sidebar ----
st.sidebar.markdown("## 🧭 User Age Group Selection")
st.sidebar.markdown("──────────────────────────────")
st.sidebar.markdown("👋 **Welcome!** Choose which group of users you'd like to explore:")
st.sidebar.markdown("""
📊 **Age Group Categories:**
- 🧒 **1–25 years** → Students, early professionals  
- 🧑‍💼 **26–50 years** → Working professionals, parents  
- 👨‍🦳 **51–75 years** → Experienced elders, retirees  
- 👵 **76–100 years** → Senior citizens and wisdom keepers  
""")
st.sidebar.markdown("──────────────────────────────")

# ---- Interactive Selection ----
age_options = ["Select an age group 👇", "1–25 🧒", "26–50 🧑‍💼", "51–75 👨‍🦳", "76–100 👵"]
age_group = st.sidebar.radio(
    "🎚️ **Select an Age Group Below:**",
    age_options,
    horizontal=True,
    index=0
)

# ---- Group Descriptions ----
group_meanings = {
    "1–25 🧒": "Students, early professionals",
    "26–50 🧑‍💼": "Working professionals, parents",
    "51–75 👨‍🦳": "Experienced elders, retirees",
    "76–100 👵": "Senior citizens"
}

# ---- Conditional Display ----
if age_group == "Select an age group 👇":
    st.warning("👋 Please select an age group from the sidebar to view user data.")
else:
    # Sidebar feedback
    st.sidebar.success(f"✅ You selected: **{age_group} ({group_meanings[age_group]})**")

    # Show tip for all except last option
    if age_group != "76–100 👵":
        st.sidebar.info("💡 Tip: Scroll through the table to see names, ages, and genders.")

    # Filter and display
    selected_group = age_group.split(" ")[0].replace("–", "-")
    filtered_users = [u for u in users if u["age_group"] == selected_group]

    st.title("👥 User Data by Age Group")
    st.subheader(f"📌 Showing Users in Age Group: {selected_group} ({group_meanings[age_group]})")

    # Table Header
    table_data = [["Name", "Age", "Gender", "Age Group"]]
    for u in filtered_users:
        table_data.append([u["name"], u["age"], u["gender"], u["age_group"]])

    # Display clean Streamlit table (no index)
    st.table(table_data)
