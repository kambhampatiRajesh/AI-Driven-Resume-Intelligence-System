# 📄 AI-Driven Resume Intelligence System

An end-to-end **AI-powered resume analysis platform** that transforms unstructured resumes (PDF/DOCX) into **structured, actionable hiring insights** using **Google Gemini, LangChain, and Streamlit**.

This project demonstrates how **Generative AI can be applied to real-world HR and recruitment workflows**, moving beyond simple keyword-based ATS systems.

---

##  Features

*  Upload **ZIP files** containing multiple resumes
*  Supports **PDF and DOCX** resume formats
*  AI-generated **professional summary rewriting**
*  Automatic **experience extraction**
*  Skill identification & counting
*  Education extraction
*  Strength analysis
*  Skill gaps & missing competencies detection
*  Profile link extraction (LinkedIn, GitHub, Portfolio)
*  Overview table for quick comparison
*  **CSV export** for ATS or HR dashboards
*  Detailed resume-by-resume analysis view

---

## Real-World Use Case

Recruiters often receive **hundreds of resumes per role**, making manual screening slow and inconsistent.

This system acts as an **AI Resume Analyst**, enabling:

* Faster candidate shortlisting
* Consistent resume evaluation
* Skill gap analysis across applicants
* Easy integration with ATS systems

---

## Project Architecture

```
Resume ZIP Upload
        ↓
ZIP Extraction (Temp Directory)
        ↓
PDF/DOCX Text Extraction
        ↓
Google Gemini (LLM)
        ↓
Structured Output (Pydantic Schema)
        ↓
Streamlit Dashboard
   ├── Overview Table (CSV Export)
   └── Detailed Resume Insights
```

---

## Tech Stack

* **Python**
* **Streamlit** – UI & dashboard
* **LangChain** – LLM orchestration
* **Google Gemini** – Resume intelligence
* **Pydantic** – Structured AI outputs
* **PyMuPDF (fitz)** – PDF parsing
* **python-docx** – DOCX parsing
* **Pandas** – Data analysis & CSV export
* **dotenv** – Environment variable management

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/ai-resume-intelligence.git
cd ai-resume-intelligence
```

### Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Setup

Create a `.env` file in the root directory:

```env
gemini=YOUR_GOOGLE_GEMINI_API_KEY
```

> Never commit your API key to GitHub.

---

## Run the Application

```bash
streamlit run app.py
```

Open your browser at:

```
http://localhost:8501
```

---

## Supported File Types

* `.pdf`
* `.docx`
* `.zip` (containing resumes)

---

## Output

### Overview Dashboard

* File name
* Experience (years)
* Skill count
* Education

### Detailed Resume View

* Professional summary
* Skills
* Strengths
* Gaps / improvements
* Profile links

### Export

* CSV file for ATS or further analysis

---

## Future Enhancements

* ATS score generation
* Job Description vs Resume matching
* Resume ranking & recommendations
* Skill gap analytics across candidates
* Database integration
* Multi-language resume support

---

## Contribution

Contributions are welcome!
Feel free to fork the repository and submit a pull request.

---






