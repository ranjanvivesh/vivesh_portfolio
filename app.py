import streamlit as st

st.set_page_config(
    page_title="Vivesh Ranjan · Portfolio",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ---------- Cozy theme ----------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Nunito:wght@400;600;700&display=swap');

:root {
  --cream: #fbf3e4;
  --paper: #fffaf0;
  --sand: #f1e4cc;
  --terracotta: #c4704f;
  --terracotta-dark: #a85a3c;
  --sage: #8a9a7b;
  --sage-light: #e3e9d8;
  --cocoa: #4a3b32;
  --muted: #8a7766;
  --line: #e6d6b8;
}

html, body, .stApp, [data-testid="stAppViewContainer"] {
  background: var(--cream) !important;
  color: var(--cocoa);
  font-family: 'Nunito', sans-serif;
  scroll-behavior: smooth;
}
[data-testid="stHeader"], footer, #MainMenu, [data-testid="stToolbar"] { display: none !important; }
.block-container { max-width: 820px; padding-top: 1.5rem; padding-bottom: 4rem; }

h1, h2, h3, .serif { font-family: 'Fraunces', serif !important; color: var(--cocoa) !important; }

/* nav */
.nav {
  display: flex; flex-wrap: wrap; gap: 8px; justify-content: center;
  padding: 10px 14px; margin-bottom: 28px;
  background: var(--paper); border: 1.5px solid var(--line); border-radius: 999px;
  position: sticky; top: 8px; z-index: 50;
  box-shadow: 0 4px 14px rgba(120, 90, 50, .08);
}
.nav a {
  color: var(--cocoa) !important; text-decoration: none !important;
  font-weight: 700; font-size: .9rem; padding: 6px 14px; border-radius: 999px;
  transition: background .2s, color .2s;
}
.nav a:hover { background: var(--terracotta); color: #fff !important; }

/* hero */
.hero {
  background: linear-gradient(135deg, var(--paper) 0%, var(--sand) 100%);
  border: 1.5px solid var(--line); border-radius: 28px;
  padding: 44px 36px; text-align: center; position: relative; overflow: hidden;
  box-shadow: 0 10px 30px rgba(120, 90, 50, .10);
}
.hero::before, .hero::after {
  content: ""; position: absolute; border-radius: 50%; opacity: .35; z-index: 0;
}
.hero::before { width: 180px; height: 180px; background: var(--sage-light); top: -60px; left: -50px; }
.hero::after { width: 140px; height: 140px; background: #f3c9b3; bottom: -50px; right: -30px; }
.hero > * { position: relative; z-index: 1; }
.hero .wave { font-size: 2.4rem; }
.hero h1 { font-size: 3rem; margin: 6px 0 4px; line-height: 1.1; }
.hero .role { color: var(--terracotta-dark); font-weight: 700; font-size: 1.1rem; margin-bottom: 14px; }
.hero p.tag { max-width: 560px; margin: 0 auto 22px; color: var(--muted); font-size: 1.02rem; line-height: 1.65; }

.btn {
  display: inline-block; margin: 4px; padding: 10px 22px; border-radius: 999px;
  font-weight: 700; text-decoration: none !important; font-size: .95rem;
  transition: transform .2s, box-shadow .2s;
}
.btn:hover { transform: translateY(-2px); box-shadow: 0 6px 14px rgba(120, 70, 40, .18); }
.btn.primary { background: var(--terracotta); color: #fff !important; }
.btn.ghost { background: transparent; color: var(--cocoa) !important; border: 1.5px solid var(--cocoa); }

/* stats */
.stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin: 22px 0 6px; }
.stat {
  background: var(--paper); border: 1.5px solid var(--line); border-radius: 18px;
  padding: 16px 8px; text-align: center;
}
.stat b { display: block; font-family: 'Fraunces', serif; font-size: 1.5rem; color: var(--terracotta-dark); }
.stat span { font-size: .82rem; color: var(--muted); font-weight: 600; }

/* sections */
.section-title { font-size: 1.9rem; margin: 46px 0 6px; display: flex; align-items: center; gap: 10px; }
.section-sub { color: var(--muted); margin-bottom: 18px; }
.card {
  background: var(--paper); border: 1.5px solid var(--line); border-radius: 22px;
  padding: 22px 24px; margin-bottom: 16px;
  box-shadow: 0 4px 14px rgba(120, 90, 50, .06);
  transition: transform .25s, box-shadow .25s;
}
.card:hover { transform: translateY(-4px); box-shadow: 0 12px 26px rgba(120, 90, 50, .14); }
.card h3 { margin: 0 0 6px; font-size: 1.3rem; }
.card ul { margin: 10px 0 12px 18px; padding: 0; line-height: 1.65; }
.card li { margin-bottom: 4px; }
.card a.link { color: var(--terracotta-dark) !important; font-weight: 700; text-decoration: none !important; border-bottom: 2px dotted var(--terracotta); }

.chip {
  display: inline-block; margin: 3px 4px 3px 0; padding: 4px 12px; border-radius: 999px;
  background: var(--sage-light); color: #4f5d44; font-size: .82rem; font-weight: 700;
}
.chip.warm { background: #f6dccb; color: #8a4a2d; }

.skill-row { margin-bottom: 14px; }
.skill-row .label { font-weight: 800; color: var(--cocoa); margin-bottom: 4px; font-size: .95rem; }

.timeline { border-left: 3px dashed var(--sage); padding-left: 20px; margin-left: 6px; }
.timeline .item { margin-bottom: 22px; position: relative; }
.timeline .item::before {
  content: ""; position: absolute; left: -29px; top: 6px; width: 14px; height: 14px;
  border-radius: 50%; background: var(--terracotta); border: 3px solid var(--cream);
}
.timeline .when { color: var(--muted); font-size: .85rem; font-weight: 700; }

.footer { text-align: center; color: var(--muted); margin-top: 60px; font-size: .9rem; }

@media (max-width: 640px) {
  .hero h1 { font-size: 2.2rem; }
  .hero { padding: 32px 18px; }
  .stats { grid-template-columns: repeat(2, 1fr); }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


def h(html: str):
    """Render HTML without markdown treating indented lines as code blocks."""
    cleaned = "\n".join(line.strip() for line in html.strip().splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


def chips(items, warm=False):
    cls = "chip warm" if warm else "chip"
    return "".join(f'<span class="{cls}">{i}</span>' for i in items)


# ---------- Data (from resume) ----------
NAME = "Vivesh Ranjan"
EMAIL = "vivesh4142@gmail.com"
PHONE = "+91 9430789658"
GITHUB = "https://github.com/ranjanvivesh"
LINKEDIN = "https://www.linkedin.com/in/vivesh-ranjan-aa886b238/"

SUMMARY = (
    "Final-year Information Science student focused on machine learning, with hands-on "
    "experience in fraud/scam detection, recommendation systems and predictive modeling. "
    "I like shipping models end to end, from messy data to a live app."
)

SKILLS = {
    "🤖 ML / Data": [
        "scikit-learn", "LightGBM", "TensorFlow", "Pandas", "NumPy", "Feature Engineering",
        "Model Evaluation (ROC-AUC, Precision/Recall, CV)", "Imbalanced Classification", "NLP", "Computer Vision",
    ],
    "💬 Languages": ["Python", "JavaScript", "C", "Solidity"],
    "🚀 Deployment & Tools": ["Streamlit", "FastAPI", "Django", "PostgreSQL", "Joblib", "Git/GitHub", "AWS Cloud Computing"],
    "🎨 Frontend": ["React", "TypeScript", "HTML5", "CSS3"],
    "🧠 CS Fundamentals": ["Data Structures & Algorithms (100+ LeetCode)", "OOPs"],
}

PROJECTS = [
    {
        "title": "IEEE-CIS Fraud Detection",
        "emoji": "🕵️",
        "stack": ["Python", "LightGBM", "scikit-learn", "Pandas"],
        "points": [
            "Built a LightGBM fraud classifier on <b>590K+</b> imbalanced IEEE-CIS transactions, merging transaction and identity tables.",
            "Engineered time, amount, email-prefix, and card/email frequency features.",
            "Validated with a chronological 80/20 holdout and AUC-based early stopping, reaching <b>0.9249 ROC-AUC</b>.",
        ],
        "links": [("Live app", "https://ieee-cis-fraud-detection-vivesh.streamlit.app/")],
    },
    {
        "title": "Spaceship Titanic Survival Predictor",
        "emoji": "🚀",
        "stack": ["Python", "LightGBM", "Streamlit"],
        "points": [
            "Trained a LightGBM classifier with cabin/group feature engineering, reaching <b>79.75%</b> cross-validated accuracy.",
            "Deployed on Streamlit Cloud, returning live predictions from user-entered passenger details.",
        ],
        "links": [("Live app", "https://spaceship-titanic-vivesh.streamlit.app/")],
    },
    {
        "title": "Merch E-commerce Website with Hybrid Recommender",
        "emoji": "🛍️",
        "stack": ["Django", "PostgreSQL", "scikit-learn", "Razorpay API"],
        "points": [
            "Hybrid recommender (TF-IDF content-based + SVD collaborative filtering); Joblib-cached artifacts cut inference latency from <b>90 ms to 10 ms</b>.",
            "Django/PostgreSQL store with OTP/Google OAuth, HMAC-verified Razorpay webhooks (0 unverified orders in 10 tests) and row-level locking (0 oversold orders in a 50-request concurrent test).",
        ],
        "links": [("GitLab repo", "https://gitlab.com/ranjanvivesh/otakuforge")],
    },
    {
        "title": "Web3 Crowdfunding Platform",
        "emoji": "⛓️",
        "stack": ["React", "Solidity", "Thirdweb SDK", "Ethers.js", "Hardhat"],
        "points": [
            "Ethereum (Sepolia) dApp in Solidity with a 4-state campaign lifecycle and reentrancy-guarded withdraw/refund logic.",
            "5 Hardhat tests, plus a React/TypeScript + Ethers.js client.",
        ],
        "links": [("GitHub repo", "https://github.com/ranjanvivesh/Web3_Based_CrowdFunding_Plaatform")],
    },
]

ACHIEVEMENTS = [
    ("🏆", "Finalist, IBZ Datathon 2026", "Built an AI/ML-based software that detects scams and alerts the user."),
    ("🏆", "Finalist, BuildVerse 2025 (Scaler School of Technology)", "Team Lead; built a RAG-based AI Therapist."),
]

CERTS = [
    ("Introduction to Machine Learning, Kaggle",
     "https://www.kaggle.com/learn/certification/awwarrviv/intro-to-machine-learning"),
    ("Intermediate Machine Learning, Kaggle",
     "https://www.kaggle.com/learn/certification/awwarrviv/intermediate-machine-learning"),
    ("Introduction to Cloud Computing on AWS for Beginners (2025), Neal Davis", None),
]

EDUCATION = [
    ("Dr. Ambedkar Institute of Technology", "B.E. in Information Science and Engineering", "Aug 2023 – Jul 2027", "Bengaluru, Karnataka"),
    ("D.A.V. Public School, Gandhinagar", "Class XII · 81.5%", "2020 – 2022", "Ranchi, Jharkhand"),
]

# ---------- Nav ----------
h("""
<div class="nav">
<a href="#about">About</a>
<a href="#skills">Skills</a>
<a href="#projects">Projects</a>
<a href="#achievements">Achievements</a>
<a href="#education">Education</a>
<a href="#contact">Contact</a>
</div>
""")

# ---------- Hero ----------
h(f"""
<div class="hero">
<div class="wave">👋</div>
<h1>Hi, I'm {NAME}</h1>
<div class="role">Machine Learning Enthusiast · Final-year ISE Student</div>
<p class="tag">{SUMMARY}</p>
<a class="btn primary" href="#projects">See my work</a>
<a class="btn ghost" href="{GITHUB}" target="_blank">GitHub</a>
<a class="btn ghost" href="{LINKEDIN}" target="_blank">LinkedIn</a>
</div>
<div class="stats">
<div class="stat"><b>0.9249</b><span>ROC-AUC on fraud data</span></div>
<div class="stat"><b>590K+</b><span>transactions modeled</span></div>
<div class="stat"><b>3</b><span>Kaggle competitions</span></div>
<div class="stat"><b>2</b><span>hackathon finals</span></div>
</div>
""")

# ---------- About ----------
h('<div id="about" class="section-title">🌱 About me</div>')
h(f"""
<div class="card">
<p style="line-height:1.75;margin:0;">
I'm a final-year Information Science and Engineering student at Dr. Ambedkar Institute of Technology, Bengaluru (graduating 2027).
My focus is machine learning: fraud and scam detection, recommendation systems and predictive modeling with scikit-learn, LightGBM, Pandas and NumPy.
I've completed Kaggle ML certifications and three Kaggle competitions, and I enjoy taking models all the way to deployment with Python, Streamlit, Django and FastAPI.
I'm currently looking for ML internships and early-career roles.
</p>
</div>
""")

# ---------- Skills ----------
h('<div id="skills" class="section-title">🧰 Skills</div>')
h('<div class="section-sub">The tools in my cozy toolbox.</div>')
skill_html = '<div class="card">'
for label, items in SKILLS.items():
    skill_html += f'<div class="skill-row"><div class="label">{label}</div>{chips(items)}</div>'
skill_html += "</div>"
h(skill_html)

# ---------- Projects ----------
h('<div id="projects" class="section-title">🛠️ Projects</div>')
h('<div class="section-sub">Things I\'ve built, trained and shipped.</div>')
for p in PROJECTS:
    lis = "".join(f"<li>{pt}</li>" for pt in p["points"])
    links = " &nbsp; ".join(f'<a class="link" href="{u}" target="_blank">{t} ↗</a>' for t, u in p["links"])
    h(f"""
<div class="card">
<h3>{p["emoji"]} {p["title"]}</h3>
<div>{chips(p["stack"], warm=True)}</div>
<ul>{lis}</ul>
{links}
</div>
""")

# ---------- Achievements ----------
h('<div id="achievements" class="section-title">🏅 Achievements & Certifications</div>')
for icon, title, desc in ACHIEVEMENTS:
    h(f'<div class="card"><h3>{icon} {title}</h3><div style="color:var(--muted)">{desc}</div></div>')
cert_items = ""
for c_title, c_url in CERTS:
    if c_url:
        cert_items += f'<li>{c_title} &nbsp;<a class="link" href="{c_url}" target="_blank">View certificate ↗</a></li>'
    else:
        cert_items += f"<li>{c_title}</li>"
cert_html = f'<div class="card"><h3>📜 Certifications</h3><ul>{cert_items}</ul></div>'
h(cert_html)

# ---------- Education ----------
h('<div id="education" class="section-title">🎓 Education</div>')
edu_html = '<div class="timeline">'
for school, degree, when, place in EDUCATION:
    edu_html += f"""
<div class="item">
<div class="when">{when} · {place}</div>
<div class="serif" style="font-size:1.2rem;font-weight:700;">{school}</div>
<div style="color:var(--muted)">{degree}</div>
</div>"""
edu_html += "</div>"
h(edu_html)

# ---------- Contact ----------
h('<div id="contact" class="section-title">☕ Let\'s chat</div>')
h(f"""
<div class="card" style="text-align:center;">
<p style="margin-top:0;line-height:1.7;">I'm open to ML internships, collaborations and a good conversation over chai.</p>
<a class="btn primary" href="mailto:{EMAIL}">✉️ {EMAIL}</a>
<a class="btn ghost" href="tel:{PHONE.replace(' ', '')}">📞 {PHONE}</a>
<br>
<a class="btn ghost" href="{GITHUB}" target="_blank">GitHub</a>
<a class="btn ghost" href="{LINKEDIN}" target="_blank">LinkedIn</a>
</div>
""")

h(f'<div class="footer">Made with 🧡 and Streamlit · © 2026 {NAME}</div>')