import streamlit as st
import pandas as pd
import plotly.express as px

def load_light_css():
    # Modern Light Theme & Soft Shadows
    st.markdown("""
        <style>
        /* Main Background - Soft Light Grey */
        .stApp { 
            background-color: #F8FAFC;
            color: #1E293B;
        }
        
        /* Sidebar - Clean White with border */
        [data-testid="stSidebar"] { 
            background-color: #FFFFFF;
            border-right: 1px solid #E2E8F0;
            box-shadow: 2px 0 10px rgba(0,0,0,0.02);
        }
        
        /* Metric Cards (White with soft shadow) */
        div[data-testid="metric-container"] {
            background-color: #FFFFFF;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.05);
            border: 1px solid #F1F5F9;
            border-top: 4px solid #3B82F6; /* Blue top accent */
            transition: transform 0.2s, box-shadow 0.2s;
        }
        div[data-testid="metric-container"]:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.08);
        }
        
        /* Metric Text */
        div[data-testid="metric-container"] label { color: #64748B !important; font-weight: 600; }
        div[data-testid="metric-container"] div[data-testid="stMetricValue"] { color: #0F172A !important; font-weight: 800; }
        
        /* Buttons */
        .stButton>button {
            background-color: #3B82F6;
            color: white;
            border-radius: 8px;
            border: none;
            font-weight: 600;
            padding: 10px 24px;
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            background-color: #2563EB;
            box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
        }
        
        /* Form Container */
        [data-testid="stForm"] {
            background-color: #FFFFFF;
            border-radius: 12px;
            padding: 25px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.05);
            border: 1px solid #E2E8F0;
        }
        
        /* Headings */
        h1, h2, h3 { color: #0F172A !important; }
        </style>
    """, unsafe_allow_html=True)

def show_dashboard():
    load_light_css()
    
    # --- Sidebar ---
    with st.sidebar:
        st.markdown("<h2 style='text-align: center; color: #3B82F6 !important;'>✨ StayAnalytics</h2>", unsafe_allow_html=True)
        st.markdown("<hr style='border-color: #E2E8F0;'>", unsafe_allow_html=True)
        st.markdown(f"<p style='color: #1E293B; font-size: 16px;'>👤 <b>{st.session_state.username}</b></p>", unsafe_allow_html=True)
        st.markdown("<p style='color: #64748B; font-size: 13px;'>Enterprise Hotel Insights</p>", unsafe_allow_html=True)
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        if st.button("🚪 Secure Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.rerun()

    # --- Main Header ---
    st.markdown("<h1 style='font-size: 2.2rem;'>📊 Booking Analytics Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #64748B; font-size: 1.1rem;'>Real-time insights and predictive analysis for hotel cancellations.</p>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    try:
        df = pd.read_csv("data/booking.csv")
        
        # --- KPI Cards ---
        col1, col2, col3 = st.columns(3)
        total = len(df)
        cancel_rate = df['is_canceled'].mean() * 100 if 'is_canceled' in df.columns else 0
        avg_lead = df['lead_time'].mean() if 'lead_time' in df.columns else 0
        
        col1.metric("Total Bookings", f"{total:,}", "+12% YoY")
        col2.metric("Cancellation Rate", f"{cancel_rate:.1f}%", "-2% Target", delta_color="inverse")
        col3.metric("Avg. Lead Time", f"{avg_lead:.0f} Days", "Stable")
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # --- Charts Section ---
        st.markdown("<h3>🔍 Deep Dive Visualizations</h3>", unsafe_allow_html=True)
        col_chart1, col_chart2 = st.columns(2)
        
        # Light Theme Chart layout
        chart_layout = dict(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#475569"),
            margin=dict(t=40, b=0, l=0, r=0)
        )

        with col_chart1:
            if 'deposit_type' in df.columns and 'is_canceled' in df.columns:
                fig1 = px.pie(df, names='deposit_type', values='is_canceled', hole=0.7, 
                              title="Cancellations by Deposit Type", 
                              color_discrete_sequence=['#3B82F6', '#10B981', '#EF4444'])
                fig1.update_layout(**chart_layout)
                fig1.update_traces(textposition='inside', textinfo='percent+label', marker=dict(line=dict(color='#FFFFFF', width=2)))
                st.plotly_chart(fig1, use_container_width=True)
                
        with col_chart2:
            if 'lead_time' in df.columns and 'is_canceled' in df.columns:
                df_filtered = df[df['lead_time'] <= 200]
                fig2 = px.histogram(df_filtered, x='lead_time', color='is_canceled', 
                                    title="Lead Time vs Cancellation Trend",
                                    color_discrete_map={0: '#10B981', 1: '#EF4444'},
                                    labels={'is_canceled': 'Status'},
                                    nbins=50)
                fig2.update_layout(**chart_layout)
                fig2.update_layout(barmode='overlay')
                fig2.update_traces(opacity=0.8)
                st.plotly_chart(fig2, use_container_width=True)

        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # --- Premium Prediction Form ---
        st.markdown("<h3>🤖 AI Risk Predictor (Simulated)</h3>", unsafe_allow_html=True)
        st.markdown("<p style='color: #64748B;'>Enter the booking details below to analyze the probability of cancellation.</p>", unsafe_allow_html=True)
        
        with st.form("premium_prediction_form"):
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                lead_time = st.number_input("📅 Lead Time (Days)", min_value=0, value=30)
            with col_b:
                deposit_type = st.selectbox("💳 Deposit Type", ["No Deposit", "Non Refund", "Refundable"])
            with col_c:
                prev_cancel = st.number_input("⚠️ Previous Cancellations", min_value=0, value=0)
            
            st.markdown("<br>", unsafe_allow_html=True)
            submit = st.form_submit_button("🔮 Analyze Cancellation Risk", use_container_width=True)
            
            if submit:
                risk_score = (lead_time / 200) + (prev_cancel * 0.3)
                if deposit_type == "Non Refund":
                    risk_score -= 0.2
                
                st.markdown("<hr style='border-color: #E2E8F0;'>", unsafe_allow_html=True)
                if risk_score > 0.5:
                    st.error("🚨 **HIGH RISK DETECTED:** This booking has a high probability of being cancelled. Immediate attention recommended.")
                else:
                    st.success("✅ **LOW RISK:** This booking is secure and unlikely to be cancelled.")

    except FileNotFoundError:
        st.error("❌ Dataset not found! Please ensure `booking.csv` is inside the `data/` folder.")