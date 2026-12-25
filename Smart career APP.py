
import streamlit as st

st.set_page_config(
    page_title="CareerGuide AI",
    page_icon="🎯",
    layout="wide"
)

# ---------- CUSTOM STYLING ----------
st.markdown("""
<style>
.main {
    background-color: #f8fafc;
}
.block-container {
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #14213d, #264b73);
    padding: 35px;
    border-radius: 15px;
    color: white;
}
.hero h1 {
    color: white;
    font-size: 38px;
}
.hero p {
    color: #e2e8f0;
    font-size: 17px;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.title("🎯 CareerGuide AI")
st.sidebar.caption("Your Personal Career Assistant")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "My Profile",
        "Career Assessment",
        "Career Recommendations",
        "Learning Roadmap",
        "Career Comparison"
    ]
)

st.sidebar.divider()
st.sidebar.info("Explore careers. Discover your potential.")

# ---------- DASHBOARD ----------
if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Find a Career That Fits You.</h1>
        <p>
        Discover suitable career options based on your education,
        interests, abilities and skills.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.subheader("Explore Your Career Journey")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Career Fields", "12")
    with col2:
        st.metric("AI Modules", "4")
    with col3:
        st.metric("Your Progress", "Not Started")

    st.write("")
    st.subheader("What would you like to do?")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("👤 Create Your Profile")
            st.write("Enter your educational background, skills and interests.")
            if st.button("Build My Profile", use_container_width=True):
                st.session_state["page"] = "My Profile"
                st.rerun()

        with st.container(border=True):
            st.subheader("💼 Explore Careers")
            st.write("Discover career options across different professional fields.")
            if st.button("Explore Careers", use_container_width=True):
                st.session_state["page"] = "Career Recommendations"
                st.rerun()

    with col2:
        with st.container(border=True):
            st.subheader("🧠 Career Assessment")
            st.write("Answer questions to identify your interests and abilities.")
            if st.button("Start Assessment", use_container_width=True):
                st.session_state["page"] = "Career Assessment"
                st.rerun()

        with st.container(border=True):
            st.subheader("🗺️ Learning Roadmap")
            st.write("Discover the skills and steps needed for your career.")
            if st.button("View Roadmap", use_container_width=True):
                st.session_state["page"] = "Learning Roadmap"
                st.rerun()

# ---------- PROFILE ----------
elif page == "My Profile":

    st.title("My Student Profile")
    st.write("Tell us about your educational background.")

    with st.form("profile_form"):

        name = st.text_input("Full Name")

        education = st.selectbox(
            "Current Education Level",
            ["Intermediate", "Bachelor's", "Master's", "Other"]
        )

        subjects = st.text_input(
            "Subjects or Academic Background",
            placeholder="e.g. Pre-Engineering, Computer Science"
        )

        interests = st.multiselect(
            "Your Interests",
            [
                "Technology", "Science", "Medicine",
                "Business", "Art and Design", "Education",
                "Law", "Finance", "Engineering",
                "Media", "Social Sciences"
            ]
        )

        skills = st.text_area(
            "Your Current Skills",
            placeholder="e.g. Python, Communication, Mathematics"
        )

        submitted = st.form_submit_button("Save Profile")

        if submitted:
            st.session_state["profile"] = {
                "name": name,
                "education": education,
                "subjects": subjects,
                "interests": interests,
                "skills": skills
            }
            st.success("Profile saved for this session.")

# ---------- CAREER ASSESSMENT ----------
elif page == "Career Assessment":

    st.title("Career Assessment")
    st.write("Answer these questions to help us understand your preferences.")

    with st.form("assessment_form"):

        q1 = st.selectbox(
            "Which type of work interests you most?",
            ["Problem Solving", "Helping People", "Creative Work",
             "Business Activities", "Research and Discovery"]
        )

        q2 = st.selectbox(
            "Which environment do you prefer?",
            ["Office", "Hospital or Laboratory", "Remote Work",
             "Outdoor Work", "Flexible Environment"]
        )

        q3 = st.selectbox(
            "What is your strongest area?",
            ["Mathematics", "Communication", "Creativity",
             "Analytical Thinking", "Practical Skills"]
        )

        q4 = st.selectbox(
            "What is your main career priority?",
            ["High Income", "Job Stability", "Personal Interest",
             "Helping Society", "Work-Life Balance"]
        )

        submitted = st.form_submit_button("Submit Assessment")

        if submitted:
            st.session_state["assessment"] = [q1, q2, q3, q4]
            st.success("Assessment answers saved for this session.")

# ---------- RECOMMENDATIONS ----------
elif page == "Career Recommendations":

    st.title("Career Recommendations")
    st.write("Your personalized career recommendations will appear here.")

    if "profile" in st.session_state:
        st.success("Student profile found.")
    else:
        st.warning("Please complete your student profile first.")

    st.info("AI recommendation engine will be connected in a later development stage.")

# ---------- ROADMAP ----------
elif page == "Learning Roadmap":

    st.title("Personalized Learning Roadmap")
    st.write("Your career-specific learning pathway will appear here.")

    st.info("A* search will generate learning pathways after the AI engine is implemented.")

# ---------- COMPARISON ----------
elif page == "Career Comparison":

    st.title("Compare Careers")
    st.write("Compare different careers based on their requirements.")

    col1, col2 = st.columns(2)

    with col1:
        career1 = st.text_input("First Career")

    with col2:
        career2 = st.text_input("Second Career")

    if st.button("Compare Careers"):
        if career1 and career2:
            st.info("Career comparison functionality will be implemented later.")
        else:
            st.warning("Please enter both career names.")
