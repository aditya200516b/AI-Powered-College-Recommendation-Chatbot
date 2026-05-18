import streamlit as st
import google.generativeai as genai

# ------------------------------------------------
# 1. PAGE CONFIG
# ------------------------------------------------
st.set_page_config(page_title="CollegeBot", layout="wide")

# ------------------------------------------------
# 2. GEMINI API CONFIG
# ------------------------------------------------
API_KEY = "AIzaSyAnMd_5mrQKXiZJa9gnt5uTQKdX5Z_KxxQ"  # <-- PUT YOUR GEMINI KEY
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")

# ------------------------------------------------
# 3. CUSTOM CSS
# ------------------------------------------------
st.markdown("""
<style>

body {
    background-color: #050814;
}

.block-container {
    display: flex;
    flex-direction: column;
    align-items: center;
}

/* Gradient Header */
.header-card {
    width: 100%;
    max-width: 1100px;
    margin-top: 40px;
    border-radius: 45px;
    padding: 40px 20px;
    text-align: center;
    background: linear-gradient(90deg, #2563eb, #6366f1, #ec4899);
    color: white;
}

.header-title {
    font-size: 56px;
    font-weight: 900;
}

.header-subtitle {
    font-size: 20px;
    margin-top: 12px;
}

/* Search Bar Container */
.search-section {
    width: 100%;
    max-width: 1000px;
    margin-top: 50px;
    position: relative;
}

/* Input Box Styling */
.search-input input {
    width: 100% !important;
    height: 58px;
    padding: 15px 130px 15px 18px !important;
    background-color: #16181F !important;
    border-radius: 14px !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    color: white !important;
    font-size: 18px;
}

/* Button placed INSIDE the input */
.search-button {
    position: absolute;
    right: 8px;
    top: 7px;
}

.search-button button {
    background: linear-gradient(90deg, #2563eb, #6366f1, #ec4899) !important;
    color: white !important;
    border-radius: 12px !important;
    padding: 10px 22px !important;
    font-size: 16px !important;
    border: none !important;
    cursor: pointer !important;
    font-weight: 600;
}

/* Output Section */
.result-card {
    width: 100%;
    max-width: 1100px;
    background: #0b0f1c;
    border-radius: 22px;
    padding: 30px;
    color: #E5E7EB;
    font-size: 18px;
    margin-top: 25px;
}

/* Footer */
.footer-note {
    text-align: center;
    margin-top: 50px;
    font-size: 14px;
    color: #a5a5a5;
}

</style>
""", unsafe_allow_html=True)


# ------------------------------------------------
# 4. HEADER UI
# ------------------------------------------------
st.markdown("""
<div class="header-card">
    <div class="header-title">CollegeBot</div>
    <div class="header-subtitle">
        Professional information on colleges: fees, placements, courses, facilities and more
    </div>
</div>
""", unsafe_allow_html=True)


# ------------------------------------------------
# 5. SEARCH BAR + BUTTON INSIDE
# ------------------------------------------------
st.markdown('<div class="search-section">', unsafe_allow_html=True)

query = st.text_input(
    "",
    placeholder="Enter a college name",
    key="search_input",
    label_visibility="collapsed",
)

# Inject button on top of input (absolute position)
search_clicked = st.button("Search", key="search_btn")
st.markdown("</div>", unsafe_allow_html=True)


# ------------------------------------------------
# 6. MAKE API REQUEST
# ------------------------------------------------
response_output = None

if search_clicked:
    if not query.strip():
        st.warning("Please enter a college name.")
    else:
        with st.spinner("Fetching college details..."):
            prompt = f"""
Provide a detailed professional profile for: {query}
Cover:
Overview, Location, Affiliation, Courses, Fees, Admission Process,
Placement Stats, Facilities, Hostel, Rankings, Contacts, Website.
"""
            try:
                result = model.generate_content(prompt)
                response_output = result.text
            except Exception as e:
                response_output = f"❌ API Error: {e}"


# ------------------------------------------------
# 7. DISPLAY RESULT
# ------------------------------------------------
if response_output:
    st.markdown(f'<div class="result-card">{response_output}</div>', unsafe_allow_html=True)


# ------------------------------------------------
# 8. FOOTER
# ------------------------------------------------
st.markdown("""
<div class="footer-note">
Note: Information may not be 100% accurate. Always verify using the official college website.
</div>
""", unsafe_allow_html=True)
