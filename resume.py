import os
import zipfile
import tempfile
from typing import Optional, List

import streamlit as st
import pandas as pd
import fitz  # PyMuPDF
from docx import Document
from dotenv import load_dotenv
from pydantic import BaseModel, Field

from langchain_google_genai import ChatGoogleGenerativeAI

# ================= ENV SETUP =================
load_dotenv()
GOOGLE_API_KEY = os.getenv("gemini")

# ================= GEMINI MODEL =================
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=GOOGLE_API_KEY,
)

# ================= STRUCTURED SCHEMA =================
class ResumeSchema(BaseModel):
    professional_summary: str = Field(
        description="Clear professional summary rewritten in a polished way"
    )
    total_experience_years: Optional[int] = Field(
        default=None, description="Total years of experience if mentioned"
    )
    skills: List[str] = Field(
        description="Extracted technical and professional skills"
    )
    education: Optional[str] = Field(
        default=None, description="Education details if available"
    )
    strengths: List[str] = Field(
        description="Key strengths of the candidate"
    )
    gaps_or_missing: List[str] = Field(
        description="Missing skills or gaps that could be improved"
    )
    profile_links: List[str] = Field(
        default=[], description="Links such as LinkedIn, GitHub, Portfolio"
    )

structured_model = model.with_structured_output(ResumeSchema)

# ================= FILE READERS =================
def read_pdf(path: str) -> str:
    doc = fitz.open(path)
    return "\n".join(page.get_text() for page in doc)

def read_docx(path: str) -> str:
    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs)

# ================= STREAMLIT UI =================
st.set_page_config(
    page_title="Resume Analyzer",
    layout="centered",
)

st.title("📄AI-Driven Resume Intelligence System")
st.write(
    "Upload a **ZIP file** containing PDF or DOCX resumes. "
    "The system will analyze, summarize, and explain each resume clearly."
)

uploaded_zip = st.file_uploader("📤 Upload Resume ZIP", type=["zip"])

# ================= PROCESSING =================
if uploaded_zip:
    extracted_rows = []
    detailed_results = []

    with st.spinner("🔍 Analyzing resumes using Gemini AI..."):
        with tempfile.TemporaryDirectory() as temp_dir:
            zip_path = os.path.join(temp_dir, "resumes.zip")

            with open(zip_path, "wb") as f:
                f.write(uploaded_zip.read())

            with zipfile.ZipFile(zip_path, "r") as zip_ref:
                zip_ref.extractall(temp_dir)

            for file_name in os.listdir(temp_dir):
                file_path = os.path.join(temp_dir, file_name)

                if file_name.lower().endswith(".pdf"):
                    resume_text = read_pdf(file_path)
                elif file_name.lower().endswith(".docx"):
                    resume_text = read_docx(file_path)
                else:
                    continue

                try:
                    result = structured_model.invoke(resume_text)
                    data = result.model_dump()
                    data["file_name"] = file_name

                    # For table view
                    extracted_rows.append({
                        "File Name": file_name,
                        "Experience (Years)": data["total_experience_years"],
                        "Skills Count": len(data["skills"]),
                        "Education": data["education"],
                    })

                    detailed_results.append(data)

                except Exception as e:
                    st.error(f"❌ Error processing {file_name}: {e}")

    # ================= RESULTS =================
    if extracted_rows:
        tab1, tab2 = st.tabs(["📊 Overview Table", "📄 Detailed Resume Analysis"])

        # ---------- TABLE VIEW ----------
        with tab1:
            df = pd.DataFrame(extracted_rows)
            st.dataframe(df, use_container_width=True)

            st.download_button(
                "⬇️ Download CSV",
                df.to_csv(index=False).encode("utf-8"),
                "resume_analysis.csv",
                "text/csv",
            )

        # ---------- DETAILED VIEW ----------
        with tab2:
            for res in detailed_results:
                st.markdown("---")
                st.subheader(f"📄 {res['file_name']}")

                st.markdown("### 🧑‍💼 Professional Summary")
                st.write(res["professional_summary"])

                st.markdown("### 🕒 Experience")
                st.write(
                    f"{res['total_experience_years']} years"
                    if res["total_experience_years"]
                    else "Not explicitly mentioned"
                )

                st.markdown("### 🛠️ Skills")
                st.write(", ".join(res["skills"]))

                st.markdown("### 🎓 Education")
                st.write(res["education"] or "Not mentioned")

                st.markdown("### ✅ Strengths")
                for s in res["strengths"]:
                    st.write(f"- {s}")

                st.markdown("### ⚠️ Gaps / Improvements")
                for g in res["gaps_or_missing"]:
                    st.write(f"- {g}")

                if res["profile_links"]:
                    st.markdown("### 🔗 Profile Links")
                    for link in res["profile_links"]:
                        st.write(link)

    else:
        st.warning("⚠️ No resumes could be processed.")
