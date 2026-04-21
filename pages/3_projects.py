import streamlit as st

# 1. Page Config
st.set_page_config(page_title="Design Portfolio | Ma. Arlyn", page_icon="🎨", layout="wide")

# --- 2. UNIFIED PURPLE SIDEBAR & PAGE DESIGN ---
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
    }

    /* Sidebar Text Colors */
    [data-testid="stSidebar"] * {
        color: #2D3748 !important;
    }
    
    /* Navigation Highlights */
    [data-testid="stSidebarNav"] li [aria-current="page"] {
        background-color: rgba(255, 255, 255, 0.5) !important;
        color: #4A148C !important;
        font-weight: bold;
        border-radius: 10px;
    }

    /* Unified Circular Profile Image */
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

    /* --- PURPLE PROJECT CARD DESIGN --- */
    h1, h2, h3 {
        color: #4A148C !important;
        font-weight: 800;
    }

    .design-card {
        background-color: #F8F4FF;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        width: 100%;
        overflow: hidden;
        border-bottom: 5px solid #805AD5;
        margin-bottom: 25px;
    }

    .card-content { padding: 20px; }
    .card-title { color: #4A148C; font-size: 18px; font-weight: bold; margin-bottom: 5px; }
    .card-description { color: #4A5568; font-size: 14px; line-height: 1.5; }

    /* Certifications Grid Styling */
    .cert-frame {
        border: 2px solid #E9D8FD;
        padding: 5px;
        border-radius: 10px;
        background-color: white;
        margin-bottom: 15px;
        height: 100%;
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

# 4. Page Header
st.title("📂 Project Portfolio")
st.write("A showcase of creative digital arts and professional growth.")
st.divider()

# 5. TABS
tab_graphics, tab_certs = st.tabs(["🎨 Graphic Design Projects", "📜 Certifications"])

# --- TAB 1: GRAPHICS DESIGN PROJECTS (MALIIT NA SIZE LAYOUT) ---
with tab_graphics:
    # Gumawa ng columns: [Side Space, Main Content, Side Space]
    # Ang '2' sa gitna ang magdidikta kung gaano kalaki ang project card mo.
    col_buffer_left, col_main, col_buffer_right = st.columns([1, 2, 1])

    with col_main:
        # Project 1: Abstract Cat
        st.markdown('<div class="design-card">', unsafe_allow_html=True)
        try:
            # Ang use_container_width=True ay susunod na lang sa size ng 'col_main'
            st.image("images/image1.png", use_container_width=True)
        except:
            st.warning("Image 1 not found")
        st.markdown("""
            <div class="card-content">
                <div class="card-title">Vibrant Pop-Art Illustration</div>
                <p class="card-description">A bold, multi-colored vector illustration exploring neo-cubism styles. Designed to showcase sharp contrast and modern digital art techniques.</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Project 2: Geometric Wolf
        st.markdown('<div class="design-card">', unsafe_allow_html=True)
        try:
            st.image("images/image2.png", use_container_width=True)
        except:
            st.warning("Image 2 not found")
        st.markdown("""
            <div class="card-content">
                <div class="card-title">Low-Poly Geometric Design</div>
                <p class="card-description">An intricate wolf portrait created through precise geometric shapes and a warm, earthy color palette. A study in symmetry and minimalist complexity.</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

# --- TAB 2: CERTIFICATIONS (3 COLUMNS) ---
with tab_certs:
    st.subheader("Professional Certifications")
    
    # List of certifications
    cert_list = [
        {"title": "Machine Learning Using Python", "img": "images/img1.png"},
        {"title": "Cyber Security Intro", "img": "images/img2.png"},
        {"title": "AI Agents for Beginners", "img": "images/img3.png"},
    
    ]

    # Create 3 columns
    cols = st.columns(3)
    
    # Loop through certs and distribute them into the 3 columns
    for i, cert in enumerate(cert_list):
        with cols[i % 3]:
            st.markdown('<div class="cert-frame">', unsafe_allow_html=True)
            try:
                st.image(cert["img"], use_container_width=True)
            except:
                st.write("🖼️ Certificate Image")
            st.markdown(f"<p style='text-align:center; font-size:12px; font-weight:bold; color:#4A148C;'>{cert['title']}</p>", unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

st.divider()
st.info("Note: All projects and certifications are part of my continuous learning journey as a Graphic Designer.")