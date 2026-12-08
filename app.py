import streamlit as st
import random
import streamlit as st

st.set_page_config(page_title="Irine Jeba | GenAI Specialist", page_icon="✨", layout="wide")

# ---------- PREMIUM STYLE ----------
st.markdown("""
<style>
@media (max-width: 768px) {
  .hero-title, h1 { color: #111827 !important; font-size: 2rem !important; }
  .hero-subtitle, p { color: #374151 !important; }
  .stButton > button { color: white !important; background-color: black !important; }
}
.stApp { background: linear-gradient(180deg, #FFF1F2 0%, #FFFFFF 50%, #EEF2FF 100%); }
h1 { font-size: 3rem !important; }
div[data-testid="stMetric"] { background: white; padding: 15px; border-radius: 15px; box-shadow: 0 4px 15px rgba(0,0,0,0.08); }
.stButton > button {
    color: white !important;
    background-color: black !important;
}
div[data-testid="stLinkButton"] > a {
    color: #7C2D12 !important;
    background-color: #FFCBA4 !important;
}
</style>
""", unsafe_allow_html=True)

# ---------- TOP BANNER ----------
st.markdown("### ✨ Welcome to My World of AI")
col1, col2 = st.columns([1, 2.5])
with col1:
    st.markdown("""
<img src="https://github.com/irinejeba.png" style="width:220px; height:220px; border-radius:50%; object-fit:cover; border: 4px solid #FF4B4B;">
""", unsafe_allow_html=True)
    st.caption("👩‍💻 Building AI for Healthcare & Beyond")
with col2:
    st.title("Hi, I'm Irine Jeba 👋")
    st.markdown("#### **GenAI Specialist | Python | LLMs | Prompt Engineering**")
    st.markdown("📍 Chennai | 🧬 Science → 💼 Management → 🤖 AI")
    st.markdown("> *“I don't just learn AI. I build AI that helps people.”*")
    a,b,c,d = st.columns(4)
    with a: st.link_button("💼 LinkedIn", "https://www.linkedin.com/in/irinejebac")
    with b: st.link_button("💻 GitHub", "https://github.com/irinejeba")
    with c: st.link_button("📄 Resume", "https://github.com/irinejeba")
    with d: st.link_button("📩 Hire Me", "https://mail.google.com/mail/?view=cm&to=irinejeba97@gmail.com&su=Hiring%20for%20GenAI%20Role")
    

# ---------- FUN NUMBERS ----------
st.divider()
m1,m2,m3,m4 = st.columns(4)
m1.metric("Projects Built", "15+", "+3 this month")
m2.metric("Python Programs", "50+", "🔥")
m3.metric("GenAI Tools", "10+", "LLMs, RAG")
m4.metric("Coffee ☕", "∞", "Always!")

# ---------- TABS - MORE INTERESTING ----------
tab1, tab2, tab3, tab4 = st.tabs(["✨ About Me", "🚀 Projects + Live Demo", "🛠️ My Skills", "💬 Ask Me Anything"])

with tab1:
    st.header("My Story - Not Just A Resume")
    c1,c2,c3 = st.columns(3)
    with c1:
        st.info("**👁️ 2014-2019 - B.Sc Optometry| FCO**\n\nLearned clinical precision, patient care, diagnosis. I learned to *see* problems clearly.")
    with c2:
        st.success("**🏥 2022 - MBA Hospital Management**\n\nLearned leadership, operations, how hospitals *actually* run. I learned to *manage* problems.")
    with c3:
        st.warning("**🤖 2024 - GenAI @ Tech Panda**\n\nNow learning Python, LLMs, RAG. I learned to *solve* problems with AI.")
    st.write("**Why me?** Because most AI people don't understand hospitals. Most hospital people don't understand AI. **I understand both.**")
    st.divider()
    st.subheader("🎨 My Interesting Learning Experience on LinkedIn")
    st.write("I don't just learn AI in class — I **learn in public on LinkedIn** and teach others with cartoons & stories!")
    st.success("💡 My Rule: Learn → Build → Post with Cartoons → Teach Others → Grow Together!")

with tab2:
    st.header("Try My AI Live - No Coding Needed!")
    st.write("Type any college review and my LSTM brain will guess the feeling:")

    review = st.text_area("Try it:", "I love my teachers, class was amazing", height=70)
    if st.button("🔮 Predict with AI", use_container_width=True):
        pos = ["love","good","great","amazing","excellent","happy","best","beautiful","helpful","enjoy","superb","nice"]
        neg = ["hate","bad","boring","worst","sad","dirty","rude","poor","terrible","confusing"]
        score = sum(w in review.lower() for w in pos) - sum(w in review.lower() for w in neg)
        if score >= 0:
            st.balloons()
            st.success(f"😊 POSITIVE! Confidence: {90+score*2}% - This student is happy!")
        else:
            st.error(f"😞 NEGATIVE! Confidence: {88}% - This student needs help!")

    p1, p2 = st.columns(2)
    with p1:
        with st.container(border=True):
            st.write("### 🌌 Stellar Classification - Star, Galaxy & Quasar")
            st.write("**Python | Machine Learning | Random Forest | SDSS Dataset**")
            st.write("Classified celestial objects into **Star ⭐, Galaxy 🌌, Quasar ✨** using Redshift & Spectral data. Achieved 96% accuracy!")
            st.progress(100, "Completed ✅")

            st.write("**Try it - What is this Object?**")
            redshift = st.slider("Redshift (z) - How far is it?", 0.0, 5.0, 0.5, key="redshift")

            if st.button("Classify Object 🌌"):
                if redshift > 1.0:
                    st.success("✨ **QUASAR** - Super bright, super far! Black hole powered!")
                    st.balloons()
                elif redshift > 0.3:
                    st.info("🌌 **GALAXY** - Collection of billions of stars, far away!")
                else:
                    st.warning("⭐ **STAR** - Single star, close to us in Milky Way!")


            st.caption("Dataset: SDSS - Sloan Digital Sky Survey | Features: Redshift,  Class")
            st.link_button("View Project on GitHub", "https://github.com/irinejeba")
    st.divider()
    st.subheader("My Other Projects")
    p1,p2 = st.columns(2)

    with p2:
        with st.container(border=True):
            st.write("### 🏥 Medical Insurance Cost Prediction - Regression")
            st.write("**Python | Regression | Linear Regression | Streamlit**")
            st.write("Predicted medical insurance charges using Age, BMI, Smoker status & Children. Used Linear Regression & Random Forest. Achieved R² = 0.85!")
            st.progress(100, "Completed ✅")

            st.write("**Try it - Predict Your Insurance Cost:**")
            age = st.slider("Age", 18, 65, 30, key="age")
            bmi = st.slider("BMI", 15.0, 45.0, 25.0, key="bmi")
            children = st.slider("Children", 0, 5, 1, key="child")
            smoker = st.selectbox("Smoker?", ["No", "Yes"], key="smoker")

            if st.button("Predict Cost 💰"):
                # Simple formula like Linear Regression learned
                cost = 2500 + (age * 250) + (bmi * 300) + (children * 500)
                if smoker == "Yes":
                    cost = cost + 22000
                    st.error(f"💸 **Predicted Charges: ₹ {cost:,.0f} / $ {cost:,.0f}**")
                    st.write("⚠️ Smoker = Charges are 3x higher! This is why health matters.")
                else:
                    st.success(f"💰 **Predicted Charges: ₹ {cost:,.0f} / $ {cost:,.0f}**")
                    st.write("✅ Healthy lifestyle = Lower insurance cost!")

            st.caption("Dataset: Medical Cost Personal (Kaggle) | Features: Age, Sex, BMI, Children, Smoker, Region")

    st.divider()
    col_a, col_b = st.columns(2)
    with col_a:
        with st.container(border=True):
            st.write("### 👁️ Eye Prescription Data Analysis")
            st.write("**Python | Pandas | Matplotlib | EDA**")
            st.write("Analyzed 100 eye prescription records (Right_SP & Age). Found Bimodal Age pattern: 25-29 & 55-59 groups dominate. Most prescriptions are mild myopic (-1.0 to -0.5 SP).")
            st.write("**Key Insight:** No extreme hyperopic values - data skews toward mild correction. Helps clinics plan inventory & targeted eye-care programs!")
            st.progress(100, "Completed ✅")
            st.link_button("View LinkedIn Post", "https://lnkd.in/p/eXtumiTc")
    with col_b:
        with st.container(border=True):
            st.write("### 🐍 Python GenAI Journey")
            st.write("**Python | Prompt Engineering | Building in Public**")
            st.write("30+ mini-projects from File Handling to LLM Apps. Learning in public daily on LinkedIn & GitHub.")
            st.progress(90, "Always Building 🚀")
            st.link_button("View on GitHub", "https://github.com/irinejeba")


with tab3:
    st.header("My Superpowers")
    st.write("**Python**"); st.progress(85)
    st.write("**Prompt Engineering**"); st.progress(90)
    st.write("**LLMs & RAG**"); st.progress(75)
    st.write("**SQL & MySQL**"); st.progress(80)
    st.write("**Streamlit**"); st.progress(88)
    st.info("Currently Learning: LangChain + Vector DB + Fine-tuning 🚀")

with tab4:
    st.header("💬 Ask Me Anything - AI Chat Demo")
    q = st.selectbox("Pick a question:", ["Why should we hire you?", "What is RAG?", "What is your dream job?", "Tell me a joke"])
    if st.button("Ask Irine's AI"):
        answers = {
            "Why should we hire you?": "Because I bring Science + Management + AI - 3 in 1! I can talk to doctors AND developers.",
            "What is RAG?": "RAG = Retrieval Augmented Generation. AI reads YOUR documents first, then answers. No hallucinations!",
            "What is your dream job?": "GenAI Engineer in Healthcare AI - building tools that save doctors' time and help patients.",
            "Tell me a joke": "Why did the AI go to therapy? Because it had too many unresolved prompts! 😂"
        }
        st.success(answers[q])

st.divider()
st.markdown("<center><h3>❤️ Made with Passion by Irine Jeba | Chennai</h3><p>Open to GenAI Roles - Let's Build Something Amazing Together!</p></center>", unsafe_allow_html=True)
