# SmartResume AI – Resume Analyzer & Generator

An AI-powered Resume Analyzer and Resume Generator built using Python. This project helps users analyze their resumes, identify important skills, match resumes with job descriptions, and generate professional resumes.

## 🚀 Project Overview

SmartResume AI is a Python-based application designed to simplify the resume-building and resume-analysis process.

It provides two main functionalities:

1. **Resume Analyzer:** Extracts information from uploaded resumes, identifies technical skills, matches keywords with job descriptions, and provides suggestions for improvement.
2. **Resume Generator:** Allows users to enter their personal, educational, professional, and technical details to generate a structured professional resume.

## ✨ Features

### 📄 Resume Analyzer
- Upload resumes in PDF format.
- Extract text from PDF documents.
- Identify technical skills and important keywords.
- Analyze resume content.
- Match resume keywords with job descriptions.
- Calculate job description matching scores.
- Identify missing skills and keywords.
- Provide resume improvement suggestions.

### 📝 Resume Generator
- Enter personal information.
- Add educational qualifications.
- Add technical skills.
- Include work experience and projects.
- Generate professional resume layouts.
- Download the generated resume in PDF format.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Streamlit | Web Application Interface |
| Pandas | Data Manipulation |
| NumPy | Numerical Operations |
| Scikit-learn | TF-IDF and Text Similarity |
| NLP | Text Processing |
| spaCy | Natural Language Processing |
| PyPDF2 / pdfplumber | PDF Text Extraction |
| ReportLab | PDF Generation |

## Data Set

This project uses a custom synthetic resume dataset
generated with assistance from Claude AI.

The dataset contains sample resume information
representing different professional categories
for resume classification and model training.

Note: The dataset is created for educational
and machine learning experimentation purposes.

## 📊 Model Performance

The machine learning model was evaluated using test data and cross-validation to measure its performance and generalization capability.

| Evaluation Metric | Result |
|---|---:|
| Testing Accuracy | **90.50%** |
| Cross-Validation Accuracy | **91.00%** |

### 📈 Performance Highlights

- **Testing Accuracy: 90.50%** – The model correctly predicted approximately 90.5% of the test samples.
- **Cross-Validation Accuracy: 91.00%** – Achieved an average accuracy of 91% across the cross-validation folds.

### 🎯 Conclusion

The model achieved consistent performance on the test dataset and during cross-validation, indicating good predictive performance and generalization.

*Note: These results represent the current evaluation and may vary depending on the dataset, preprocessing techniques, and model configuration.*

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/parthrudrawar/AI_Resume_Analyzer_Generator.git
```

### 2. Navigate to the Project Directory

```bash
cd AI_Resume_Analyzer_Generator
```
 Local URL: http://localhost:8501

### 5. Install Required Libraries

### 6. Run the Application

```bash
streamlit run classifier_web_final.py
```

## 📊 How It Works

**Resume Analyzer Workflow:**

1. Upload a resume in PDF format.
2. Extract resume text.
3. Preprocess the extracted text.
4. Identify skills and keywords.
5. Compare resume content with the job description.
6. Calculate the matching score.
7. Display analysis results and improvement suggestions.

**Resume Generator Workflow:**

1. Enter personal information.
2. Add educational qualifications.
3. Enter technical skills.
4. Add projects and work experience.
5. Select a resume template.
6. Generate and download the PDF resume.

## 🎯 Project Objectives

- Automate resume information extraction.
- Apply NLP techniques to resume analysis.
- Improve resume and job description matching.
- Identify relevant technical skills.
- Generate professional resumes through a simple interface.
- Build a practical application using Python and Machine Learning concepts.

## 🔮 Future Improvements

- Advanced NLP-based skill extraction.
- Multiple professional resume templates.
- AI-based resume improvement recommendations.
- LinkedIn profile analysis.
- Support for DOCX resume uploads.
- Advanced job recommendation system.

## 👨‍💻 Author

**Parth Rudrawar**

- GitHub: https://github.com/parthrudrawar12
- LinkedIn: https://www.linkedin.com/in/parth-rudrawar-4ba046360/

---

⭐ If you find this project useful, consider giving it a star!