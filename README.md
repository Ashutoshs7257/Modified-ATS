# 📄 AI Resume Analyzer & ATS Match Evaluator

An AI-powered Resume Analyzer built using Python, Streamlit, and Google's Gemini API. The application evaluates resumes against job descriptions, provides personalized feedback, and helps candidates understand how well their profiles match job requirements.

## 🚀 Features

- **Resume Evaluation:** Analyze resumes using AI-powered insights.
- **ATS Match Analysis:** Evaluate resume relevance against a given job description.
- **PDF Resume Upload:** Upload resumes in PDF format.
- **AI-Powered Feedback:** Identify strengths, skill gaps, and improvement areas.
- **Career Recommendations:** Discover alternative job roles based on your resume.
- **Interactive UI:** Simple and user-friendly Streamlit interface.
- **Light & Dark Theme:** Theme-aware application design.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| Google Gemini API | AI-powered resume analysis |
| PyPDF2 | PDF text extraction |
| Python-dotenv | Environment variable management |
| Plotly | Interactive visualizations (if enabled) |

## 📁 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── .streamlit/
    └── config.toml
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Resume-Analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your Gemini API key

Create a `.env` file in the project directory:

```env
GOOGLE_API_KEY=your_google_api_key
```

Never upload your API key or `.env` file to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

## 💡 How It Works

1. Upload your resume in PDF format.
2. Paste the target job description.
3. Select Resume Evaluation or ATS Match Analysis.
4. Let Gemini analyze the resume.
5. Review the generated feedback and recommendations.

## ☁️ Deployment

The application can be deployed using Streamlit Community Cloud.

Configure the following secret in your deployment settings:

```toml
GOOGLE_API_KEY = "your_google_api_key"
```

## 🔮 Future Improvements

- Structured ATS scoring dashboard.
- Resume keyword extraction and visualization.
- Resume improvement recommendations.
- Support for additional resume formats.
- Downloadable AI-generated analysis reports.

## 👨‍💻 Author

**Ashutosh Sharma**

Electronics & Computer Science Engineering Student

[GitHub](https://github.com/Ashutoshs7257)

---

⭐ If you find this project useful, consider giving it a star!