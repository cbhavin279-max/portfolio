import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Bhavin Chauhan | Portfolio",
    page_icon="👨‍💻",
    layout="wide"
)

# ===== YOUR INFO =====
NAME = "Bhavin Chauhan"
ROLE = "Frontend Developer"
DESCRIPTION = """
I design and develop modern, responsive and user-friendly websites
using Python, HTML, CSS, JavaScript and React.
"""
LINKEDIN = "www.linkedin.com/in/bhavin-chauhan-a266763b2"
EMAIL = "cbhavin279@gmail.com"
# =====================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Poppins:wght@600;700&display=swap');
.stApp {
    background:
        radial-gradient(circle at 80% 20%, rgba(124, 92, 255, 0.25), transparent 30%),
        radial-gradient(circle at 10% 80%, rgba(38, 208, 206, 0.15), transparent 30%),
        #080d18;
    color: white;
}
.block-container { max-width: 1200px; padding-top: 40px; }
header[data-testid="stHeader"] { display: none; }
#MainMenu, footer { display: none; }
.logo { font-family: "Poppins"; font-size: 25px; font-weight: 700; margin-bottom: 80px; }
.dot { color: #36ddd4; }
.status {
    display: inline-block; padding: 8px 15px; margin-bottom: 20px;
    border: 1px solid rgba(255,255,255,0.15); border-radius: 50px;
    background: rgba(255,255,255,0.05); color: #b4bdcc; font-size: 14px;
}
.green-dot { color: #4ade80; }
.main-title { font-family: "Poppins"; font-size: 65px; line-height: 1.1; letter-spacing: -3px; margin: 0; }
.gradient-text {
    color: transparent;
    background: linear-gradient(90deg, #36ddd4, #9b77ff);
    background-clip: text; -webkit-background-clip: text;
}
.role { font-family: "Poppins"; font-size: 28px; color: #e2e8f0; margin: 18px 0; }
.description { color: #aab4c5; font-size: 17px; line-height: 1.8; max-width: 600px; }
.buttons { display: flex; gap: 15px; margin-top: 30px; }
.button {
    padding: 14px 24px; border-radius: 50px; font-weight: 700;
    text-decoration: none !important; transition: 0.3s;
}
.linkedin-button { color: #071015 !important; background: linear-gradient(135deg, #36ddd4, #816dff); }
.resume-button { border: 1px solid rgba(255,255,255,0.20); background: rgba(255,255,255,0.05); color: white !important; }
.button:hover { transform: translateY(-3px); }
.email-link { display: inline-block; margin-top: 25px; color: #aab4c5 !important; font-weight: 600; text-decoration: none; }
.email-link:hover { color: #36ddd4 !important; }
[data-testid="stImage"] img {
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 35px;
    box-shadow: 0 30px 70px rgba(0,0,0,0.50);
}
</style>
""", unsafe_allow_html=True)

st.markdown(f'<div class="logo">{NAME}<span class="dot">.</span></div>', unsafe_allow_html=True)

left, right = st.columns([1.3, 0.7], gap="large")

with left:
    st.markdown(f"""
    <div class="status"><span class="green-dot">●</span> Available for opportunities</div>
    <h1 class="main-title">Hello, I'm<br><span class="gradient-text">{NAME}</span></h1>
    <h2 class="role">{ROLE}</h2>
    <p class="description">{DESCRIPTION}</p>
    <div class="buttons">
        <a class="button linkedin-button" href="{LINKEDIN}" target="_blank">LinkedIn Profile ↗</a>
        <a class="button resume-button" href="resume.pdf" download>Download Resume</a>
    </div>
    <a class="email-link" href="mailto:{EMAIL}">Email me: {EMAIL} ↗</a>
    """, unsafe_allow_html=True)

with right:
    # Try JPG first, then PNG
    if Path("profile.jpg").exists():
        st.image("profile.jpg", use_container_width=True)
    elif Path("profile.png").exists():
        st.image("profile.png", use_container_width=True)
    else:
        st.info("Add a real photo named 'profile.jpg' to your folder.")
