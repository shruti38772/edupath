import streamlit as st
import json
import pandas as pd
import os
from model_engine import predict_career
import plotly.graph_objects as go

# Page Configuration
st.set_page_config(page_title="One-Stop Personalized Career & Education Advisor", layout="wide", page_icon="🎓")

# Custom CSS for Professional Look
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
        font-weight: bold;
    }
    .stRadio > label {
        font-weight: bold;
        color: #1f77b4;
    }
    .css-1kyxreq {
        justify-content: center;
    }
    </style>
    """, unsafe_allow_html=True)

# Load Data
@st.cache_data
def load_data():
    with open('users.json', 'r') as f:
        users = json.load(f)
    with open('careers.json', 'r') as f:
        careers = json.load(f)
    colleges = pd.read_csv('colleges.csv')
    return users, careers, colleges

users, careers, colleges = load_data()

# Session State for Login
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = ""

# Sidebar Login
st.sidebar.title("👤 Login")
if not st.session_state.logged_in:
    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")
    if st.sidebar.button("Login"):
        if username in users and users[username] == password:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.sidebar.success(f"Logged in as {username}")
            st.rerun()
        else:
            st.sidebar.error("Invalid credentials")
else:
    st.sidebar.success(f"Welcome, {st.session_state.username}!")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

# Main Application Logic
if not st.session_state.logged_in:
    st.title("One-Stop Personalized Career & Education Advisor 🎓")
    st.info("Please login from the sidebar to access your personalized career roadmap.")
    st.markdown("""
    ### Why Personalized Career & Education Advisorh?
    * **ML Powered:** Predictive analysis based on your academic profile.
    * **Regional Focus:** Database of government colleges in Maharashtra.
    * **Roadmaps:** Step-by-step guidance for your dream career.
    """)
    st.image("https://www.bing.com/th/id/OIP.kWrXJj6n1O6oO_4FGWjtigHaGJ?w=213&h=211&c=8&rs=1&qlt=90&o=6&dpr=1.5&pid=3.1&rm=2", caption="Empowering Education for All")

else:
    st.title(f"Dashboard: {st.session_state.username.capitalize()}")
    
    tab1, tab2, tab3 = st.tabs(["📋 Profile & Test", "🚀 Career Recommendation", "🏫 College Directory"])

    with tab1:
        st.header("Step 1: Your Profile & Aptitude Test")
        
        # Student Profile Section
        st.subheader("Academic Profile")
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            math_score = st.number_input("Average Mathematics Marks (%)", 0, 100, 75)
            sci_score = st.number_input("Average Science Marks (%)", 0, 100, 70)
        with col_p2:
            interest = st.selectbox("Primary Interest Area", ["Technology", "Business", "Public Service", "Healthcare", "Art"])
            current_edu = st.text_input("Current Education (e.g., 12th Sci, FY B.Sc)", "12th Standard")

        st.divider()
        st.subheader("Detailed Aptitude Test (12 Questions)")
        st.info("Answer the following questions to help our AI understand your strengths.")

        # Question Bank
        questions = [
            {"q": "1. If all Bloops are Razzies and all Razzies are Lazzies, are all Bloops definitely Lazzies?", "cat": "logical", "opts": ["Yes", "No", "Maybe"]},
            {"q": "2. Complete the series: 2, 6, 12, 20, 30, ?", "cat": "numerical", "opts": ["36", "40", "42", "48"]},
            {"q": "3. Which word is an antonym of 'AMBIGUOUS'?", "cat": "verbal", "opts": ["Vague", "Clear", "Uncertain", "Hidden"]},
            {"q": "4. If you have 3 apples and you take away 2, how many apples do you have?", "cat": "numerical", "opts": ["1", "2", "3", "0"]},
            {"q": "5. A clock shows 3:15. What is the angle between the hands?", "cat": "logical", "opts": ["0°", "7.5°", "15°", "90°"]},
            {"q": "6. Which of these sounds most like a 'Creative' solution to a problem?", "cat": "creative", "opts": ["Following the manual", "Asking a friend", "Combining two unrelated tools", "Waiting for help"]},
            {"q": "7. Identify the correctly spelled word:", "cat": "verbal", "opts": ["Accomodation", "Accommodation", "Acomodation", "Accomodatoin"]},
            {"q": "8. A train 150m long passes a pole in 15 seconds. What is its speed in km/h?", "cat": "numerical", "opts": ["30", "36", "45", "54"]},
            {"q": "9. If 'WATER' is coded as 'XBUFS', how is 'FIRE' coded?", "cat": "logical", "opts": ["GJFS", "EHQD", "GJSF", "HKGT"]},
            {"q": "10. You are given a brick. List a use for it other than building a wall.", "cat": "creative", "opts": ["Doorstop", "Paperweight", "Crushing spices", "All of these"]},
            {"q": "11. Choose the word that best completes: 'The scientist's ____ approach led to a breakthrough.'", "cat": "verbal", "opts": ["Casual", "Methodical", "Hasty", "Ignorant"]},
            {"q": "12. In a group of 15 people, 7 like Tea, 8 like Coffee. 3 like both. How many like neither?", "cat": "logical", "opts": ["0", "3", "5", "2"]}
        ]

        # Correct Answers for Scoring
        correct_answers = {
            "1. If all Bloops are Razzies and all Razzies are Lazzies, are all Bloops definitely Lazzies?": "Yes",
            "2. Complete the series: 2, 6, 12, 20, 30, ?": "42",
            "3. Which word is an antonym of 'AMBIGUOUS'?": "Clear",
            "4. If you have 3 apples and you take away 2, how many apples do you have?": "2",
            "5. A clock shows 3:15. What is the angle between the hands?": "7.5°",
            "6. Which of these sounds most like a 'Creative' solution to a problem?": "Combining two unrelated tools",
            "7. Identify the correctly spelled word:": "Accommodation",
            "8. A train 150m long passes a pole in 15 seconds. What is its speed in km/h?": "36",
            "9. If 'WATER' is coded as 'XBUFS', how is 'FIRE' coded?": "GJSF",
            "10. You are given a brick. List a use for it other than building a wall.": "All of these",
            "11. Choose the word that best completes: 'The scientist's ____ approach led to a breakthrough.'": "Methodical",
            "12. In a group of 15 people, 7 like Tea, 8 like Coffee. 3 like both. How many like neither?": "3"
        }

        user_answers = {}
        for item in questions:
            user_answers[item['q']] = st.radio(item['q'], item['opts'], index=None)

        if st.button("Submit Test & Generate Results"):
            if None in user_answers.values():
                st.warning("Please answer all questions before submitting.")
            else:
                with st.spinner("Calculating your score and matching career paths..."):
                    # Scoring Logic
                    scores = {"logical": 0, "numerical": 0, "verbal": 0, "creative": 0}
                    for q_text, ans in user_answers.items():
                        category = next(item['cat'] for item in questions if item['q'] == q_text)
                        if ans == correct_answers[q_text]:
                            scores[category] += 1
                    
                    # Normalize scores to 1-10 scale for the ML engine
                    logical_score = (scores["logical"] / 4) * 10
                    numerical_score = (scores["numerical"] / 3) * 10
                    verbal_score = (scores["verbal"] / 3) * 10
                    creative_score = (scores["creative"] / 2) * 10
                    
                    # Combined score for ML prediction
                    # We average Numerical and Logical for the 'logical' feature of the model
                    avg_logical = (logical_score + numerical_score) / 2
                    
                    career, confidence = predict_career(math_score, sci_score, avg_logical, creative_score, interest)
                    
                    st.session_state.career_result = career
                    st.session_state.confidence = confidence
                    st.session_state.scores = [math_score, sci_score, avg_logical*10, creative_score*10, verbal_score*10]
                    st.success("Test Submitted Successfully! View your report in the 'Career Recommendation' tab.")

    with tab2:
        if 'career_result' in st.session_state:
            st.header(f"Recommended Career: {st.session_state.career_result}")
            st.metric(label="Match Confidence", value=f"{st.session_state.confidence:.2f}%")
            
            # Radar Chart for Visualization
            categories = ['Math', 'Science', 'Logical', 'Creative', 'Verbal']
            fig = go.Figure()
            fig.add_trace(go.Scatterpolar(
                r=st.session_state.scores,
                theta=categories,
                fill='toself',
                name='Your Profile'
            ))
            fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 100])), showlegend=False)
            st.plotly_chart(fig)
            
            # Roadmap & Description
            career_info = careers.get(st.session_state.career_result, {})
            st.subheader("Career Description")
            st.write(career_info.get("description", "No description available."))
            
            st.subheader("Step-by-Step Roadmap")
            roadmap = career_info.get("roadmap", [])
            for i, step in enumerate(roadmap):
                st.markdown(f"**Step {i+1}:** {step}")
        else:
            st.warning("Please complete the Profile & Test tab first.")

    with tab3:
        st.header("Government College Directory")
        search = st.text_input("Search by College Name or City")
        
        filtered_df = colleges.copy()
        if search:
            filtered_df = colleges[colleges['Name'].str.contains(search, case=False) | colleges['Location'].str.contains(search, case=False)]
            
        st.dataframe(filtered_df, use_container_width=True)
        st.markdown("---")
        st.caption("Data source: Regional Education Directorate (Simulated for Prototype)")
