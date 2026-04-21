import streamlit as st

# --- 1. CONSISTENT PAGE CONFIG ---
st.set_page_config(page_title="Contact Me | Ma. Arlyn", page_icon="📬", layout="wide")

# --- 2. UNIFIED PURPLE THEME CSS ---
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

    /* Unified Circular Profile Image sa Sidebar */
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

    /* Header & Text Styling */
    h1, h2, h3 {
        color: #4A148C !important;
        font-weight: 800;
    }

    /* Form & Button Styling - Purple Theme */
    .stButton>button {
        background-color: #805AD5;
        color: white;
        border-radius: 8px;
        width: 100%;
        border: none;
        padding: 10px;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #4A148C;
        color: white;
    }
    
    /* Form Container */
    .contact-container {
        background-color: #F8F4FF; 
        padding: 30px; 
        border-radius: 15px; 
        border-left: 5px solid #805AD5;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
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
    st.markdown("<p style='text-align: center; font-size: 13px; font-weight: 600; color: #4A148C;'>BSCS Student |Graphic Designer</p>", unsafe_allow_html=True)
    st.write("---")

# --- 4. CONTACT ME CONTENT ---
st.title("📬 Contact Me")
st.write("I'm always open to new opportunities and collaborations. Feel free to reach out!")

# Centering the form
col_space1, col_form, col_space2 = st.columns([1, 2, 1])

with col_form:
    st.markdown('<div class="contact-container">', unsafe_allow_html=True)
    with st.form("contact_form"):
        st.markdown("<h3 style='margin-top:0;'>Send a Message</h3>", unsafe_allow_html=True)
        name = st.text_input("Full Name")
        email_from = st.text_input("Your Email Address")
        message = st.text_area("How can I help you?")
        submit = st.form_submit_button("Send Message")
        
        if submit:
            if name and email_from and message:
                st.success(f"Thank you, {name}! Your message has been received.")
            else:
                st.error("Please fill out all fields.")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.subheader("Connect with Me")
    
    # Professional layout for contact info
    c1, c2 = st.columns(2)
    
    with c1:
        # In-update na ang link base sa binigay mong FB profile
        st.markdown(f"👤 **Facebook:** [Ma. Arlyn Alcantara](https://www.facebook.com/MalaAlcantara19)")
    with c2:
        st.markdown(f"📧 **Gmail:** alcantaraarlyn01@gmail.com")

st.divider()
st.info("Response time: Within 24-48 hours.")