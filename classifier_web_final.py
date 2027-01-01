


# import base64
# import io
# import pickle
# from pathlib import Path

# import matplotlib.pyplot as plt
# import pandas as pd
# import streamlit as st
# from docx import Document
# from pypdf import PdfReader

# try:  # PDF download is optional: pip install reportlab
#     from reportlab.lib.styles import getSampleStyleSheet
#     from reportlab.platypus import Paragraph, SimpleDocTemplate
#     HAS_PDF = True
# except ImportError:
#     HAS_PDF = False

# st.set_page_config(page_title="ResumeAI | Resume Classifier", page_icon="📄", layout="wide")

# BASE_DIR = Path(__file__).resolve().parent
# MODEL_PATH = BASE_DIR / "resume_clssififer.pkl"

# # Put your image here, or paste a full path, e.g. Path(r"C:\Users\Parth\Pictures\bg.jpg")
# BG_IMAGE_PATH = BASE_DIR / "background_dark.jpg"


# @st.cache_resource
# def load_model(model_path):
#     with model_path.open("rb") as file:
#         return pickle.load(file)


# def set_background(image_path):
#     """Use the image if it exists; otherwise a soft gradient. Never raises."""
#     background = "linear-gradient(135deg, #020617, #0f172a, #134e4a)"
#     found = False
#     try:
#         if image_path.is_file():
#             data = base64.b64encode(image_path.read_bytes()).decode()
#             kind = "png" if image_path.suffix.lower() == ".png" else "jpeg"
#             background = (
#                 "linear-gradient(rgba(2,6,23,.78), rgba(2,6,23,.78)), "
#                 f"url('data:image/{kind};base64,{data}')"
#             )
#             found = True
#     except OSError:
#         pass

#     st.markdown(
#         f"""
#         <style>
#         .stApp {{ background: {background}; background-size: cover;
#                   background-attachment: fixed; }}
#         .stApp, .stApp p, .stApp label, .stApp li, .stApp h1, .stApp h2, .stApp h3,
#         [data-testid="stMetricValue"], [data-testid="stCaptionContainer"] {{
#             color: #ffffff !important; }}
#         .stApp p, .stApp label, .stApp li, .stApp input, .stApp textarea {{
#             font-family: "Segoe UI", Arial, sans-serif; font-size: 1.05rem; }}
#         [data-testid="stHeader"] {{ background: transparent; }}
#         [data-testid="stSidebar"] {{ background: #020617; }}
#         .stApp input, .stApp textarea, [data-baseweb="input"], [data-baseweb="base-input"],
#         [data-baseweb="textarea"], [data-testid="stFileUploaderDropzone"],
#         [data-testid="stExpander"] details, [data-testid="stCode"] pre,
#         [data-testid="stCode"] code {{
#             background-color: #1e293b !important; color: #ffffff !important; }}
#         .stApp input::placeholder, .stApp textarea::placeholder {{ color: #94a3b8; }}
#         .stButton button, .stDownloadButton button,
#         [data-testid="stFileUploaderDropzone"] button {{
#             background-color: #2563eb !important; color: #ffffff !important;
#             border: none; border-radius: 8px; font-weight: bold; }}
#         [data-testid="stMetric"], [data-testid="stAlertContainer"] {{
#             background: #0f172a; padding: 20px; border-radius: 12px;
#             border: 1px solid #334155; }}
#         </style>
#         """,
#         unsafe_allow_html=True,
#     )
#     return found


# def extract_text(uploaded_file):
#     name = uploaded_file.name.lower()
#     text = ""
#     if name.endswith(".pdf"):
#         text = "\n".join(p.extract_text() or "" for p in PdfReader(uploaded_file).pages)
#     elif name.endswith(".docx"):
#         doc = Document(uploaded_file)
#         lines = [p.text for p in doc.paragraphs]
#         for table in doc.tables:
#             for row in table.rows:
#                 lines.append(" ".join(cell.text for cell in row.cells))
#         text = "\n".join(lines)
#     return text.strip()


# def make_docx(name, contact, sections):
#     doc = Document()
#     doc.add_heading(name, 0)
#     doc.add_paragraph(contact)
#     for title, body in sections:
#         doc.add_heading(title, level=1)
#         for line in body.splitlines():
#             if line.strip():
#                 doc.add_paragraph(line.strip())
#     buffer = io.BytesIO()
#     doc.save(buffer)
#     return buffer.getvalue()


# def make_pdf(name, contact, sections):
#     def safe(text):
#         return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

#     styles = getSampleStyleSheet()
#     story = [Paragraph(safe(name), styles["Title"]), Paragraph(safe(contact), styles["Normal"])]
#     for title, body in sections:
#         story.append(Paragraph(title, styles["Heading2"]))
#         story += [Paragraph(safe(l.strip()), styles["Normal"])
#                   for l in body.splitlines() if l.strip()]
#     buffer = io.BytesIO()
#     SimpleDocTemplate(buffer).build(story)
#     return buffer.getvalue()


# try:
#     if not MODEL_PATH.is_file():
#         st.error(f"Model file not found. Place {MODEL_PATH.name} in {BASE_DIR}")
#         st.stop()
#     model = load_model(MODEL_PATH)
# except Exception as error:
#     st.error(f"Could not load the trained model: {error}")
#     st.stop()

# bg_found = set_background(BG_IMAGE_PATH)

# # ---------- Sidebar ----------
# st.sidebar.title("📄 ResumeAI")
# menu = st.sidebar.radio(
#     "Navigation", ["Home", "Resume Analyzer", "Resume Builder", "About Project"]
# )
# st.sidebar.divider()
# st.sidebar.caption("Background image path")
# st.sidebar.code(str(BG_IMAGE_PATH), language=None)
# if not bg_found:
#     st.sidebar.caption("No image there yet, so a gradient is shown.")

# # ---------- Home ----------
# if menu == "Home":
#     st.title("Welcome to ResumeAI 👋")
#     st.write("Create a resume, or upload one to find a suitable job category.")
#     col1, col2, col3 = st.columns(3)
#     col1.metric("Model Testing Accuracy", "90.50%")
#     col2.metric("Cross Validation", "91.00%")
#     col3.metric("Job Categories", "25")
#     st.info("Choose Resume Builder or Resume Analyzer from the sidebar.")

# # ---------- Analyzer ----------
# elif menu == "Resume Analyzer":
#     st.title("📄 Resume Analyzer")
#     uploaded_file = st.file_uploader("Upload your resume", type=["pdf", "docx"])
#     resume_text = ""
#     if uploaded_file is not None:
#         try:
#             resume_text = extract_text(uploaded_file)
#             if resume_text:
#                 st.success(f"Extracted {len(resume_text)} characters.")
#                 with st.expander("👁 Preview Resume"):
#                     st.text_area("Extracted content", resume_text, height=250)
#             else:
#                 st.warning("No text found. A scanned PDF needs OCR.")
#         except Exception as error:
#             st.error(f"Resume extraction failed: {error}")

#     manual_text = st.text_area("Or paste your resume text", height=180)

#     if st.button("🚀 Predict Job Category", use_container_width=True):
#         final_text = "\n".join(t.strip() for t in (resume_text, manual_text) if t.strip())
#         if not final_text:
#             st.warning("Please upload a resume or paste resume text.")
#         else:
#             try:
#                 prediction = model.predict([final_text])[0]
#                 st.success("Resume analysis completed!")
#                 st.markdown(f"## 🎯 {prediction}")

#                 if hasattr(model, "predict_proba") and hasattr(model, "classes_"):
#                     probs = model.predict_proba([final_text])[0]
#                     top = probs.argsort()[::-1][:3]
#                     results = pd.DataFrame({
#                         "Job Category": [str(model.classes_[i]) for i in top],
#                         "Probability (%)": [round(float(probs[i]) * 100, 2) for i in top],
#                     })
#                     st.dataframe(results, use_container_width=True, hide_index=True)
#                     fig, ax = plt.subplots(figsize=(9, 4))
#                     bars = ax.bar(results["Job Category"], results["Probability (%)"])
#                     ax.bar_label(bars, fmt="%.2f%%", padding=3)
#                     ax.set_ylim(0, 110)
#                     ax.set_ylabel("Probability (%)")
#                     fig.tight_layout()
#                     st.pyplot(fig)
#                     plt.close(fig)

#                 st.download_button(
#                     "Download Prediction Report",
#                     f"RESUMEAI REPORT\n\nPredicted Job Category: {prediction}\n",
#                     "ResumeAI_Report.txt",
#                     "text/plain",
#                 )
#             except Exception as error:
#                 st.error(f"Prediction error: {error}")

# # ---------- Builder ----------
# elif menu == "Resume Builder":
#     st.title("📝 Create Your Resume")
#     col1, col2 = st.columns(2)
#     name = col1.text_input("Full Name")
#     email = col2.text_input("Email Address")
#     phone = col1.text_input("Phone Number")
#     location = col2.text_input("Location")
#     links = st.text_input("LinkedIn / GitHub")

#     fields = [
#         ("Career Objective", st.text_area("Career Objective")),
#         ("Technical Skills", st.text_area("Technical Skills")),
#         ("Education", st.text_area("Education")),
#         ("Projects", st.text_area("Projects")),
#         ("Experience", st.text_area("Experience / Internship")),
#         ("Certifications", st.text_area("Certifications")),
#     ]
#     sections = [(title, body) for title, body in fields if body.strip()]

#     if not name.strip():
#         st.info("Enter your name to enable the download buttons.")
#     else:
#         contact = " | ".join(v.strip() for v in (email, phone, location, links) if v.strip())
#         file_name = name.strip().replace(" ", "_") + "_Resume"
#         left, right = st.columns(2)
#         left.download_button(
#             "⬇️ Download DOCX",
#             make_docx(name, contact, sections),
#             f"{file_name}.docx",
#             "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
#         )
#         if HAS_PDF:
#             right.download_button(
#                 "⬇️ Download PDF",
#                 make_pdf(name, contact, sections),
#                 f"{file_name}.pdf",
#                 "application/pdf",
#             )
#         else:
#             right.caption("For PDF download run: pip install reportlab")

# # ---------- About ----------
# else:
#     st.title("ℹ️ About ResumeAI")
#     st.write("An NLP application that predicts job categories from resume text.")
#     st.markdown("Python, Pandas, Scikit-learn, TF-IDF, Streamlit, Matplotlib, python-docx")
#     st.write("Training Accuracy: 94.25%")
#     st.write("Testing Accuracy: 90.50%")
#     st.write("Cross Validation: 91.00%")
#     st.write("Total Job Categories: 25")


import base64
import html
import io
import pickle
from pathlib import Path

import streamlit as st
from docx import Document
from pypdf import PdfReader

try:  # PDF download is optional: pip install reportlab
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import Paragraph, SimpleDocTemplate
    HAS_PDF = True
except ImportError:
    HAS_PDF = False

st.set_page_config(page_title="ResumeAI", page_icon="📄", layout="wide",
                   initial_sidebar_state="collapsed")

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "resume_clssififer.pkl"
BG_IMAGE_PATH = BASE_DIR / "background_dark.jpg"  # optional

PAGES = ["Home", "Analyzer", "Builder", "About"]
PERSONAL = {"b_name": "Full name", "b_email": "Email", "b_phone": "Phone",
            "b_location": "Location", "b_links": "LinkedIn / GitHub"}
SECTIONS = {"b_objective": "Career Objective", "b_skills": "Technical Skills",
            "b_education": "Education", "b_projects": "Projects",
            "b_experience": "Experience / Internship", "b_certs": "Certifications"}

# Keep typed values when the user switches pages
for key in list(PERSONAL) + list(SECTIONS) + ["a_text"]:
    st.session_state[key] = st.session_state.get(key, "")
st.session_state.setdefault("page", "Home")
st.session_state.setdefault("result", None)
st.session_state.setdefault("upload_id", 0)


# ---------- Callbacks ----------
def go(page):
    st.session_state.page = page


def clear_analyzer():
    st.session_state.result = None
    st.session_state.a_text = ""
    st.session_state.upload_id += 1  # a new key empties the file uploader


def clear_builder():
    for key in list(PERSONAL) + list(SECTIONS):
        st.session_state[key] = ""


# ---------- Styling ----------
def apply_style():
    background = "#0b1220"
    if BG_IMAGE_PATH.is_file():
        data = base64.b64encode(BG_IMAGE_PATH.read_bytes()).decode()
        background = ("linear-gradient(rgba(11,18,32,.88), rgba(11,18,32,.88)), "
                      f"url('data:image/jpeg;base64,{data}') center/cover fixed")

    css = """
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;700;800&display=swap');
    .stApp { background: BACKGROUND; }
    .stApp, .stApp p, .stApp label, .stApp li, .stApp input, .stApp textarea,
    .stApp h1, .stApp h2, .stApp h3, .stApp button {
        font-family: 'Plus Jakarta Sans', 'Segoe UI', sans-serif !important; }
    .stApp, .stApp p, .stApp label, .stApp li, .stApp h1, .stApp h2, .stApp h3 { color: #e8eefc; }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stSidebar"], [data-testid="collapsedControl"], footer { display: none; }
    .block-container { max-width: 1120px; padding-top: 2.5rem; }
    .brand { font-size: 1.5rem; font-weight: 800; }
    .hero { padding: 3.5rem 0 2rem; }
    .hero h1 { font-size: clamp(2.2rem, 5vw, 3.6rem); line-height: 1.12;
               letter-spacing: -.02em; max-width: 16ch; }
    .hero p { font-size: 1.15rem; color: #a9b7d6; max-width: 55ch; }
    .card { background: #131d33; border: 1px solid #25324f; border-radius: 14px;
            padding: 1.5rem; margin-bottom: 1rem; }
    .card h3 { margin: 0 0 .4rem; font-size: 1.15rem; }
    .card p { color: #a9b7d6; margin: 0; }
    .bar { background: #25324f; border-radius: 99px; height: 10px; margin: .35rem 0 1rem; }
    .bar div { background: #5b8cff; border-radius: 99px; height: 10px; }
    .paper { background: #fff; border-radius: 6px; padding: 2rem; min-height: 420px;
             overflow-wrap: anywhere; }
    .stApp .paper * { color: #1b2333; }
    .paper h2 { margin: 0; padding: 0; }
    .paper h4 { border-bottom: 2px solid #3563d9; margin: 1.1rem 0 .4rem; padding-bottom: .2rem; }
    .stApp input, .stApp textarea, [data-baseweb="input"], [data-baseweb="base-input"],
    [data-baseweb="textarea"], [data-testid="stFileUploaderDropzone"],
    [data-testid="stExpander"] details {
        background-color: #131d33 !important; color: #fff !important; }
    .stApp button { border-radius: 8px; font-weight: 700; min-height: 44px;
        background: #1a2642 !important; border: 1px solid #33436a !important; color: #fff !important; }
    .stApp button[kind="primary"], .stApp [data-testid="stBaseButton-primary"] {
        background: #3563d9 !important; border-color: #3563d9 !important; }
    .stApp button:hover { border-color: #8fb0ff !important; }
    .foot { text-align: center; color: #7f8db0; border-top: 1px solid #25324f;
            margin-top: 3rem; padding-top: 1.2rem; }
    """
    st.markdown(f"<style>{css.replace('BACKGROUND', background)}</style>",
                unsafe_allow_html=True)


def card(title, text):
    st.markdown(f'<div class="card"><h3>{title}</h3><p>{text}</p></div>',
                unsafe_allow_html=True)


# ---------- Helpers ----------
@st.cache_resource
def load_model(path):
    with path.open("rb") as file:
        return pickle.load(file)


def extract_text(file):
    if file.name.lower().endswith(".pdf"):
        return "\n".join(p.extract_text() or "" for p in PdfReader(file).pages).strip()
    doc = Document(file)
    lines = [p.text for p in doc.paragraphs]
    for table in doc.tables:
        lines += [" ".join(c.text for c in row.cells) for row in table.rows]
    return "\n".join(lines).strip()


def make_docx(name, contact, sections):
    doc = Document()
    doc.add_heading(name, 0)
    doc.add_paragraph(contact)
    for title, body in sections:
        doc.add_heading(title, level=1)
        for line in body.splitlines():
            if line.strip():
                doc.add_paragraph(line.strip())
    buffer = io.BytesIO()
    doc.save(buffer)
    return buffer.getvalue()


def make_pdf(name, contact, sections):
    styles = getSampleStyleSheet()
    story = [Paragraph(html.escape(name), styles["Title"]),
             Paragraph(html.escape(contact), styles["Normal"])]
    for title, body in sections:
        story.append(Paragraph(title, styles["Heading2"]))
        story += [Paragraph(html.escape(line.strip()), styles["Normal"])
                  for line in body.splitlines() if line.strip()]
    buffer = io.BytesIO()
    SimpleDocTemplate(buffer).build(story)
    return buffer.getvalue()


apply_style()

try:
    model = load_model(MODEL_PATH)
except Exception as error:
    st.error(f"Could not load {MODEL_PATH.name}. Keep it in {BASE_DIR}. Details: {error}")
    st.stop()

# ---------- Top navigation bar ----------
brand, *cols = st.columns([3, 1, 1, 1, 1])
brand.markdown('<div class="brand">📄 ResumeAI</div>', unsafe_allow_html=True)
for col, page in zip(cols, PAGES):
    col.button(page, key=f"nav_{page}", on_click=go, args=(page,),
               type="primary" if st.session_state.page == page else "secondary",
               use_container_width=True)
page = st.session_state.page

# ---------- Home ----------
if page == "Home":
    st.markdown(
        '<div class="hero"><h1>Find the job role your resume fits</h1>'
        '<p>Upload a resume to get its job category, or build a clean new one '
        'and download it in minutes.</p></div>', unsafe_allow_html=True)
    left, right, _ = st.columns([1, 1, 2])
    left.button("Analyze my resume", type="primary", on_click=go, args=("Analyzer",),
                use_container_width=True)
    right.button("Build a resume", on_click=go, args=("Builder",), use_container_width=True)
    st.write("")
    c1, c2, c3 = st.columns(3)
    with c1:
        card("90.50% testing accuracy", "Measured on the model's test data.")
    with c2:
        card("91.00% cross validation", "Score across validation folds.")
    with c3:
        card("25 job categories", "Your resume is matched against all of them.")

# ---------- Analyzer ----------
elif page == "Analyzer":
    st.title("Resume analyzer")
    left, right = st.columns(2, gap="large")
    with left:
        file = st.file_uploader("Upload your resume", type=["pdf", "docx"],
                                key=f"upload_{st.session_state.upload_id}")
        resume_text = ""
        if file:
            try:
                resume_text = extract_text(file)
                if resume_text:
                    with st.expander("Preview extracted text"):
                        st.text(resume_text)
                else:
                    st.warning("No text found. A scanned PDF needs OCR.")
            except Exception as error:
                st.error(f"Could not read the file: {error}")
        st.text_area("Or paste your resume text", key="a_text", height=180)
        b1, b2 = st.columns(2)
        predict = b1.button("Predict category", type="primary", use_container_width=True)
        b2.button("Clear", on_click=clear_analyzer, use_container_width=True)

        if predict:
            text = "\n".join(t for t in (resume_text, st.session_state.a_text.strip()) if t)
            st.session_state.result = None
            if not text:
                st.warning("Upload a resume or paste its text first.")
            else:
                try:
                    top = []
                    if hasattr(model, "predict_proba"):
                        probs = model.predict_proba([text])[0]
                        top = [(str(model.classes_[i]), float(probs[i]) * 100)
                               for i in probs.argsort()[::-1][:3]]
                    st.session_state.result = (str(model.predict([text])[0]), top)
                except Exception as error:
                    st.error(f"Prediction error: {error}")

    with right:
        if st.session_state.result is None:
            card("Your result appears here", "Add a resume, then select Predict category.")
        else:
            label, top = st.session_state.result
            card("Predicted job category", "")
            st.header(label)
            report = f"RESUMEAI REPORT\n\nPredicted job category: {label}\n"
            for role, score in top:
                st.markdown(
                    f'{html.escape(role)}: <b>{score:.2f}%</b>'
                    f'<div class="bar"><div style="width:{score:.2f}%"></div></div>',
                    unsafe_allow_html=True)
                report += f"{role}: {score:.2f}%\n"
            st.download_button("Download report", report, "ResumeAI_Report.txt",
                               use_container_width=True)

# ---------- Builder ----------
elif page == "Builder":
    st.title("Resume builder")
    form, preview = st.columns(2, gap="large")
    with form:
        for key, label in PERSONAL.items():
            st.text_input(label, key=key)
        for key, label in SECTIONS.items():
            st.text_area(label, key=key)

    values = st.session_state
    name = values.b_name.strip()
    contact = " | ".join(values[k].strip() for k in list(PERSONAL)[1:] if values[k].strip())
    sections = [(title, values[k]) for k, title in SECTIONS.items() if values[k].strip()]

    with preview:
        paper = f"<h2>{html.escape(name or 'Your Name')}</h2><div>{html.escape(contact)}</div>"
        for title, body in sections:
            lines = "<br>".join(html.escape(x.strip()) for x in body.splitlines() if x.strip())
            paper += f"<h4>{title}</h4><div>{lines}</div>"
        st.markdown(f'<div class="paper">{paper}</div>', unsafe_allow_html=True)
        st.write("")
        b1, b2, b3 = st.columns(3)
        if name:
            file_name = name.replace(" ", "_") + "_Resume"
            b1.download_button("Download DOCX", make_docx(name, contact, sections),
                               f"{file_name}.docx", type="primary", use_container_width=True)
            if HAS_PDF:
                b2.download_button("Download PDF", make_pdf(name, contact, sections),
                                   f"{file_name}.pdf", type="primary", use_container_width=True)
            else:
                b2.caption("For PDF: pip install reportlab")
        else:
            b1.caption("Enter your name to download.")
        b3.button("Clear", on_click=clear_builder, use_container_width=True)

# ---------- About ----------
else:
    st.title("About ResumeAI")
    st.write("A machine learning app that predicts job categories from resume text.")
    c1, c2 = st.columns(2)
    with c1:
        card("Technology", "Python, Scikit-learn, TF-IDF, Streamlit, python-docx, pypdf")
    with c2:
        card("Model scores", "Training 94.25%, testing 90.50%, cross validation 91.00%")

st.markdown('<div class="foot">ResumeAI, a machine learning project</div>',
            unsafe_allow_html=True)
