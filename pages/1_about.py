import streamlit as st

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(page_title="About Me | Ma. Arlyn", layout="wide")

# --- 2. PLAIN LIGHT PURPLE SIDEBAR & STYLING ---
st.markdown("""
    <style>
    .stApp {
        background-color: #FFFFFF !important;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    }

    /* SIDEBAR STYLING - Plain Light Purple (Consistency) */
    [data-testid="stSidebar"] {
        background-color: #D6BCFA !important;
        background-image: none !important;
    }

    [data-testid="stSidebar"] * {
        color: #2D3748 !important;
    }
    
    [data-testid="stSidebarNav"] li [aria-current="page"] {
        background-color: rgba(255, 255, 255, 0.5) !important;
        color: #4A148C !important;
        font-weight: bold;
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

    /* Timeline & Hobby Card Styling */
    .timeline-item {
        border-left: 3px solid #805AD5;
        padding-left: 20px;
        margin-bottom: 15px;
    }

    .hobby-card {
        background-color: #F3E5F5;
        padding: 15px;
        border-radius: 10px;
        border-top: 3px solid #805AD5;
        height: 100%;
        color: #2D3748;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SIDEBAR CONTENT ---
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

# --- 4. ABOUT ME CONTENT ---
st.title("🧑‍💻 About Me")

# Row 1: Education
st.subheader("🎓 Education")
col_edu_1, col_edu_2 = st.columns([1, 1], gap="large")

with col_edu_1:
    st.markdown("""
        <div class="timeline-item">
            <h4 style='color: #6B46C1; margin-bottom: 0;'>2023 - Present</h4>
            <p><b>BS in Computer Science</b><br>DEBESMSCAT</p>
        </div>
        <div class="timeline-item">
            <h4 style='color: #6B46C1; margin-bottom: 0;'>2017 - 2023</h4>
            <p><b>High School </b><br>Cabitan National High School</p>
        </div>
    """, unsafe_allow_html=True)

with col_edu_2:
    st.markdown("""
        <div class="timeline-item">
            <h4 style='color: #6B46C1; margin-bottom: 0;'>2012 - 2017</h4>
            <p><b>Elementary Education</b><br>Cabitan Central School</p>
        </div>
    """, unsafe_allow_html=True)

st.divider()

# Row 2: Hobbies Section
st.subheader("🎨 Personal Interests & Hobbies")
st.write("In my free time, I immerse myself in creative and relaxing activities that fuel my passion as a designer and student.")

h_col1, h_col2, h_col3 = st.columns(3)

with h_col1:
    st.markdown("""
        <div class="hobby-card">
            <h4>📖 Literature</h4>
            <p>I enjoy reading stories on <b>Wattpad</b>, which helps spark my imagination and creative thinking.</p>
        </div>
    """, unsafe_allow_html=True)

with h_col2:
    st.markdown("""
        <div class="hobby-card">
            <h4>🎬 Entertainment</h4>
            <p>I love watching <b>Korean movies</b>. It's my way of relaxing while appreciating different visual styles and storytelling.</p>
        </div>
    """, unsafe_allow_html=True)

with h_col3:
    st.markdown("""
        <div class="hobby-card">
            <h4>🎨 Creative Exploration</h4>
            <p>I constantly <b>explore graphic design</b> during my free time to refine my skills and stay updated with new trends.</p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Summary Section
st.info("""
**Summary:** I am a motivated BSCS student who balances technical studies with creative pursuits. 
My interest in graphic design, coupled with my love for stories and digital media, allows me to approach problems with a unique, artistic perspective.
""")