import streamlit as st

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Ma. Arlyn | Portfolio", 
    page_icon="🎨", 
    layout="wide"
)

st.markdown("""
    <style>
    /* SIDEBAR STYLING - Plain Light Purple */
    [data-testid="stSidebar"] {
        background-color: #D6BCFA !important; /* Light Purple Plain */
        background-image: none !important;
    }

    /* Sidebar Text & Navigation Color */
    [data-testid="stSidebar"] * {
        color: #2D3748 !important; /* Darker text for better contrast on light purple */
    }

    /* Navigation Link Highlights */
    [data-testid="stSidebarNav"] li [aria-current="page"] {
        background-color: rgba(255, 255, 255, 0.5) !important;
        color: #4A148C !important;
        font-weight: bold;
        border-radius: 10px;
    }
    
    /* Hover Effect para sa sidebar links */
    [data-testid="stSidebarNav"] li:hover {
        background-color: rgba(255, 255, 255, 0.3) !important;
        border-radius: 10px;
    }
    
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

    .sidebar-specialization {
        text-align: center;
        font-size: 13px;
        font-weight: 600;
        line-height: 1.4;
        padding: 0 10px;
        color: #4A148C;
    }

    /* MAIN CONTENT AREA */
    .stApp {
        background-color: #FFFFFF;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SIDEBAR NAVIGATION CONTENT ---
with st.sidebar:
    st.markdown('<div class="sidebar-img-container">', unsafe_allow_html=True)
    try:
        st.image("images/profile.png") 
    except:
        st.write("👤")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<h2 style='text-align: center; margin-bottom: 0; color: #4A148C;'>Ma. Arlyn Alcantara</h2>", unsafe_allow_html=True)
    st.markdown("""
        <div class="sidebar-specialization">
            BSCS Student | Graphic Designer
        </div>
    """, unsafe_allow_html=True)
    st.write("---")

# --- 4. MAIN HOMEPAGE CONTENT (Centered Layout) ---
col1, col2, col3 = st.columns([1, 6, 1])

with col2:
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    
    # Main Welcome Title
    st.markdown("<h1 style='text-align: center; color: #6B46C1; font-size: 3.5rem; font-weight: 800; line-height: 1.1; text-transform: uppercase;'>WELCOME TO MY PORTFOLIO</h1>", unsafe_allow_html=True)

    # Greeting Name
    st.markdown("<h2 style='text-align: center; color: #805AD5; font-weight: 700; font-size: 2rem; margin-top: 20px;'>Hi! I'm Ma. Arlyn Alcantara</h2>", unsafe_allow_html=True)

    # Comprehensive Description Text
    st.markdown("""
        <p style='text-align: center; font-size: 1.25rem; color: #4A5568; line-height: 1.6; max-width: 850px; margin: 0 auto; margin-top: 15px;'>
            I am a dedicated <b>Computer Science student</b> with a deep passion for <b>Graphic Design</b>. 
            By blending technical logic with creative visual storytelling, I specialize in crafting clean, 
            impactful designs that communicate ideas effectively. Whether it's through code or digital art, 
            I am committed to excellence and continuous learning in the ever-evolving world of technology and design.
        </p>
    """, unsafe_allow_html=True)

    # Location/Status Section
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-weight: bold; color: #6B46C1; font-size: 1.1rem;'>✨ Passionate Learner | Visual Storyteller | Tech Enthusiast</p>", unsafe_allow_html=True)