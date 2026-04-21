import streamlit as st

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(page_title="Technical Skills | Ma. Arlyn", layout="wide")

# --- 2. UNIFIED LIGHT PURPLE STYLING ---
st.markdown("""
    <style>
    /* Main Page Reset */
    .stApp {
        background-color: #FFFFFF !important;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    }

    /* SIDEBAR STYLING - Plain Light Purple */
    [data-testid="stSidebar"] {
        background-color: #D6BCFA !important;
        background-image: none !important;
        overflow: hidden;
    }

    /* Sidebar Content Colors */
    [data-testid="stSidebar"] * {
        color: #2D3748 !important;
    }
    
    /* Navigation Link Highlights */
    [data-testid="stSidebarNav"] li [aria-current="page"] {
        background-color: rgba(255, 255, 255, 0.5) !important;
        color: #4A148C !important;
        font-weight: bold;
        border-radius: 10px;
    }

    /* Profile Image Frame */
    .sidebar-img-container {
        display: flex;
        justify-content: center;
        padding-top: 30px;
        padding-bottom: 10px;
    }
    .sidebar-img-container img {
        width: 120px;
        height: 120px;
        border-radius: 50%;
        border: 3px solid white;
        object-fit: cover;
    }

    /* CUSTOM PURPLE PROGRESS BAR */
    /* Kinukulayan nito ang punong parte ng bar */
    div[data-testid="stMarkdownContainer"] + div[data-testid="stVerticalBlock"] > div[data-testid="stHorizontalBlock"] .stProgress > div > div > div > div {
        background-color: #805AD5 !important;
    }
    
    /* Global class para sa lahat ng progress bars sa page */
    .stProgress > div > div > div > div {
        background-color: #9F7AEA !important;
    }

    /* Header & Text Styling */
    h1, h2, h3 {
        color: #4A148C !important;
    }
    
    /* Customize info/success boxes to match purple theme */
    .stAlert {
        background-color: #F3E5F5 !important;
        color: #4A148C !important;
        border: 1px solid #D6BCFA !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. CONSISTENT SIDEBAR CONTENT ---
with st.sidebar:
    st.markdown('<div class="sidebar-img-container">', unsafe_allow_html=True)
    try:
        st.image("images/profile.png") 
    except:
        st.write("👤") 
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<h2 style='text-align: center; margin-bottom: 0; color: #4A148C;'>Ma. Arlyn Alcantara</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 13px; font-weight: 600; color: #4A148C;'>BSCS Student | Graphic Designer</p>", unsafe_allow_html=True)
    st.write("---")

# --- 4. TECHNICAL SKILLS CONTENT ---
st.title("🛠️ Technical Skills")
st.write("Visual storytelling through digital tools and creative precision.")

col1, col2 = st.columns(2, gap="large")

with col1:
    st.subheader("Design Softwares")
    st.write("Photoshop & Canva")
    st.progress(95)
    st.write("Adobe Illustrator")
    st.progress(90)
    st.write("Figma (UI/UX)")
    st.progress(85)

with col2:
    st.subheader("Core Competencies")
    st.write("Typography & Branding")
    st.progress(95)
    st.write("Color Theory")
    st.progress(90)
    st.write("Layout & Composition")
    st.progress(92)

st.divider()

# --- 5. OTHER TOOLS ---
st.subheader("Professional Toolbox")
t1, t2, t3, t4 = st.columns(4)
with t1:
    st.info("Microsoft Office")
with t2:
    st.info("Visual Research")
with t3:
    st.info("Asset Management")
with t4:
    st.info("Digital Illustration")

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
    <div style="background-color: #E9D8FD; padding: 20px; border-radius: 10px; border-left: 5px solid #805AD5;">
        <p style="color: #4A148C; margin: 0; font-weight: bold;">
            Pro-Tip: My workflow focuses on maintaining brand consistency while pushing the boundaries of modern digital aesthetics.
        </p>
    </div>
""", unsafe_allow_html=True)