import streamlit as st
from src.database import init_db
from src.auth import signup_user, login_user
from src.dashboard import show_dashboard

st.set_page_config(page_title="StayAnalytics | Login", page_icon="🏨", layout="wide", initial_sidebar_state="collapsed")

# Hide Streamlit default elements and apply Light Theme Login
st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Soft Light Background */
    .stApp { background-color: #F8FAFC; }
    
    /* Login Tabs Styling */
    .stTabs [data-baseweb="tab-list"] { justify-content: center; }
    .stTabs [data-baseweb="tab"] { color: #64748B; font-weight: 600; font-size: 16px; }
    .stTabs [aria-selected="true"] { color: #3B82F6 !important; border-bottom-color: #3B82F6 !important; }
    
    /* Input fields (White with soft border) */
    .stTextInput>div>div>input { 
        background-color: #FFFFFF; 
        color: #1E293B; 
        border-radius: 8px; 
        border: 1px solid #CBD5E1; 
        padding: 10px;
    }
    .stTextInput>div>div>input:focus {
        border-color: #3B82F6;
        box-shadow: 0 0 0 1px #3B82F6;
    }
    </style>
""", unsafe_allow_html=True)

init_db()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""

if not st.session_state.logged_in:
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown("<h1 style='text-align: center; color: #0F172A; font-size: 2.5rem; margin-bottom: 0;'>🏨 StayAnalytics</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #64748B; font-size: 1.1rem;'>Enterprise Hotel Dashboard</p>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        
        tab1, tab2 = st.tabs(["🔐 Login", "📝 Signup"])
        
        with tab1:
            st.subheader("Welcome Back")
            l_user = st.text_input("Username", key="l_user", placeholder="Enter your username")
            l_pass = st.text_input("Password", type="password", key="l_pass", placeholder="Enter your password")
            if st.button("Login", use_container_width=True):
                if login_user(l_user, l_pass):
                    st.session_state.logged_in = True
                    st.session_state.username = l_user
                    st.rerun()
                else:
                    st.error("Invalid username or password")
                    
        with tab2:
            st.subheader("Create an Account")
            s_user = st.text_input("New Username", key="s_user", placeholder="Choose a username")
            s_pass = st.text_input("New Password", type="password", key="s_pass", placeholder="Create a strong password")
            c_pass = st.text_input("Confirm Password", type="password", key="c_pass", placeholder="Re-enter password")
            if st.button("Signup", use_container_width=True):
                if not s_user or not s_pass:
                    st.error("Please fill all fields")
                elif len(s_pass) < 6:
                    st.error("Password must be at least 6 characters")
                elif s_pass != c_pass:
                    st.error("Passwords do not match")
                else:
                    success, msg = signup_user(s_user, s_pass)
                    if success:
                        st.success("Account created! Please switch to the Login tab.")
                    else:
                        st.error(msg)
else:
    show_dashboard()