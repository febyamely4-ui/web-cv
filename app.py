import streamlit as st

st.set_page_config(page_title="Web CV & Portfolio", page_icon="💻", layout="wide")

# --- SIDEBAR (PROFILE & CONTACT) ---
with st.sidebar:
    # Make sure "foto.jpg" is in the same folder as app.py (add # in front if not ready yet)
    st.image("foto.jpeg", width=160)
    st.title("Feby Amelya")
    st.write("🎓 **Information Systems Undergraduate**")
    st.write("📍 Medan, North Sumatra, Indonesia")
    st.divider()
    
    st.subheader("📬 Contact & Links")
    st.link_button("📧 Email Me", "mailto:feby.amely4@gmail.com", use_container_width=True)
    st.link_button("💬 WhatsApp", "https://wa.me/6283132198790", use_container_width=True)
    st.link_button("💻 GitHub", "https://github.com/febyamely4-ui", use_container_width=True)

    import glob

    pdf_files = glob.glob("*.pdf")
    if pdf_files:
        with open(pdf_files[0], "rb") as file:
            st.download_button(
                label="📄 Download Application Letter",
                data=file,
                file_name="Application_Letter.pdf",
                mime="application/pdf",
                use_container_width=True
            )

    st.divider()
    st.subheader("🌐 Languages")
    st.write("- **Indonesian:** Native")
    st.write("- **English:** Basic / Technical Reading")

# --- MAIN PAGE ---
st.title("Welcome to My Digital Portfolio!")
st.write(
    "I am a Fresh Graduate **Information Systems** undergraduate with a vocational background in "
    "**Computer and Network Engineering (TKJ)**. Currently focused on building a strong foundation in "
    "**Python programming**, **Database Systems**, and administrative data operations."
)

# Quick Highlights
m1, m2, m3 = st.columns(3)
m1.metric("Current Education", "Fresh Graduate", "Information Systems")
m2.metric("Vocational Background", "SMK TKJ", "Networking & Hardware")
m3.metric("Internship Experience", "2 Placements", "Government Agencies")

st.divider()

# --- NAVIGATION TABS ---
tab_cv, tab_porto, tab_karakter = st.tabs([
    "📄 Resume & Certifications", 
    "🚀 Experience & Projects", 
    "⚖️ Strengths & Growth"
])

# TAB 1: RESUME, SKILLS & CERTIFICATIONS
with tab_cv:
    col_edu, col_skill = st.columns(2)
    
    with col_edu:
        st.subheader("🎓 Education")
        st.write("**B.Sc. in Information Systems** — Muhammadiyah University of North Sumatera (2026 – 2030)")
        st.caption("Relevant Coursework: Algorithms & Programming (Python), Database Concepts, Introduction to Information Systems.")
        
        st.write("**Vocational High School (SMK) in Computer & Network Engineering (TKJ)** — Brigjend Katamso 1 Vocational High School (2023 – 2026)")
        st.caption("Core Competencies: Local Area Networking (LAN), MikroTik Configuration, Server Administration, Hardware Troubleshooting.")

        st.subheader("🏅 Certifications")
        with st.expander("📄 Competency Certification (UKK) in Computer & Network Engineering (2026)"):
            st.write("Certified in network installation, basic routing configuration, and PC troubleshooting.")
            # Remove the # below when you add the certificate image file
            st.image("ukk.jpeg", use_container_width=True)

        with st.expander("📄 Internship Completion Certificates — Disnaker & Disdamkarmat"):
            st.write("Completed two vocational internship placements in government administrative and operational support.")
            st.image("disnaker.jpeg", caption= "Dinas Ketenagakerjaan Sumatra Utara Certificate", use_container_width=True)
            st.image("damkar.jpeg", caption= "Dinas Pemadam Kebakaran dan Penyelamatan Kota Medan Certificate", use_container_width=True)

    with col_skill:
        st.subheader("🛠️ Technical & Administrative Skills")
        st.write("**Programming & Data**")
        st.markdown(
            "- Python (Fundamentals & Streamlit)\n"
            "- Database Systems (ERD & Basic SQL)\n"
            "- Git & GitHub Version Control"
        )
        
        st.write("**IT Infrastructure & Office Operations**")
        st.markdown(
            "- Network Configuration & MikroTik\n"
            "- Hardware & OS Troubleshooting\n"
            "- Digital Archiving & Microsoft Office Suite"
        )

# TAB 2: EXPERIENCE & PROJECTS
with tab_porto:
    st.subheader("📂 Internship Experience & Projects")
    
    with st.expander("1. Field Work Practice (PKL) — Fire and Rescue Department (Disdamkarmat)", expanded=True):
        st.write("**Role:** Administrative & Operational Support Intern | **Agency:** Disdamkarmat")
        st.markdown(
            "- Managed administrative records and structured digital archiving for daily departmental operations.\n"
            "- Operated office computer systems to ensure accurate and timely daily reporting.\n"
            "- Developed high discipline, attention to detail, and teamwork in a fast-paced public service environment."
        )

    with st.expander("2. Field Work Practice (PKL) — Manpower Office (Disnaker)", expanded=True):
        st.write("**Role:** Data & Public Service Administrative Intern | **Agency:** Disnaker")
        st.markdown(
            "- Assisted in data entry, verification, and recapitulation of employment administration records.\n"
            "- Supported public information workflows for job seekers and local stakeholders.\n"
            "- Adapted quickly to government bureaucracy and structured document management."
        )

    with st.expander("3. Interactive Web CV & Portfolio (Personal Project, 2026)"):
        st.write("**Tech Stack:** Python, Streamlit, GitHub")
        st.write(
            "Designed and deployed a responsive personal portfolio website using pure Python to showcase "
            "academic progress, technical skills, and internship experiences."
        )

# TAB 3: STRENGTHS & AREAS FOR GROWTH
with tab_karakter:
    st.subheader("Self-Evaluation")
    c_plus, c_minus = st.columns(2)
    
    with c_plus:
        st.success("**Key Strengths**")
        st.markdown(
            "- **Bridging Infrastructure & Software:** A TKJ background combined with Information Systems studies helps me understand both hardware/networks and software logic.\n"
            "- **Proven Workplace Discipline:** Two internships at **Disnaker** and **Disdamkarmat** trained me in data accuracy, digital filing, and professional communication.\n"
            "- **Adaptable Problem-Solver:** Accustomed to hands-on technical troubleshooting and learning new tools independently."
        )
        
    with c_minus:
        st.warning("**Areas for Growth (Weaknesses & Action Plan)**")
        st.markdown(
            "- **Early-Stage Coding Experience:** Started formal programming in college; actively closing the gap by building hands-on Python projects like this web portfolio.\n"
            "- **Over-Analyzing Minor Errors:** Sometimes spend extra time debugging small details; currently practicing structured time-boxing to stay efficient."
        )
st.snow()
st.divider()
st.subheader("✨ Hobbies")

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.markdown("#### 🎮 Gaming")
        st.caption("Multiplayer & simulation games")

with col2:
    with st.container(border=True):
        st.markdown("#### 📖 Reading")
        st.caption("Novels, History & Critical Discussions")

with col3:
    with st.container(border=True):
        st.markdown("#### 📸 Photography")
        st.caption("Street & landscape photography")
