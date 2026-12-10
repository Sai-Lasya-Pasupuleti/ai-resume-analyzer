# AI Resume Analyzer

A Streamlit web app that compares a resume with a job description. It extracts the text from a PDF or DOCX resume, scores how closely the resume matches the job using TF-IDF and cosine similarity, and lists which of the job's skills the resume already covers and which are missing.

![Resume upload screen](screenshots/upload.png)

## The problem it solves

Job seekers often send the same resume to every posting, and many applications are filtered by keyword before a person reads them. It is hard to tell how well a resume lines up with a specific job just by reading both. This app gives a quick, repeatable answer: a similarity score, the skills you already show, and the skills the posting asks for that your resume does not mention, so you know what to tailor.

## Key features

- **Resume upload:** accepts text-based PDF and DOCX files.
- **Text extraction:** reads every page of a PDF with `pypdf` and every paragraph of a DOCX with `python-docx`.
- **Match score:** builds TF-IDF vectors (single words and two-word phrases, English stop words removed) for the resume and the job description, then reports their cosine similarity as a percentage.
- **Skill detection:** checks both texts against a list of 32 technical and professional skills, such as Python, SQL, machine learning, Docker, and communication.
- **Matched vs. missing skills:** shows the job's skills that your resume covers in green and the skills to develop in yellow.
- **Coverage chart:** a Plotly donut chart of matched vs. missing skills.
- **Input validation:** clear error messages when no file is uploaded, the job description is empty, or the PDF has no extractable text (for example, a scanned image).

## Technologies used

| Area | Tools |
|---|---|
| Language | Python 3 |
| User interface | Streamlit |
| Text similarity | scikit-learn (`TfidfVectorizer`, `cosine_similarity`) |
| File parsing | pypdf, python-docx |
| Data and charts | Pandas, Plotly Express |

## How to run it

**Requirements:** Python 3.9 or newer and Git.

```bash
# 1. Clone the repository
git clone https://github.com/Sai-Lasya-Pasupuleti/ai-resume-analyzer.git
cd ai-resume-analyzer

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# 3. Install the dependencies
pip install -r requirements.txt

# 4. Start the app
streamlit run app.py
```

Streamlit opens the app in your browser at `http://localhost:8501`. Uploaded resumes are processed in memory and are not saved to disk.

## Example usage

1. Upload a resume in PDF or DOCX format.
2. Paste a job description into the text box.
3. Click **Analyze Resume**.

For the screenshots I used a fictional sample resume (a Python, SQL, and Pandas student profile) and this job description:

> Data Analyst Intern. Requirements: Python, SQL, Pandas, data analysis, data visualization, machine learning, Tableau or Excel, Git, and strong communication skills. Experience with AWS or Docker is a plus.

The app returned:

```
Resume Match Score   16.87%
Matched Skills       8   Python, SQL, Data Analysis, Pandas, Git, Excel,
                         Communication, Data Visualization
Missing Skills       3   Machine Learning, AWS, Docker
```

The match score is low even though most skills match. TF-IDF compares all of the words in both documents, and a full resume contains many words that never appear in a short job posting. The skill lists are the more useful signal, and the app says so on screen.

## Screenshots

| Match score and coverage | Matched skills and skills to develop |
|---|---|
| ![Analysis results](screenshots/results.png) | ![Skill breakdown](screenshots/skills.png) |

## Testing

The project has no automated tests yet. To check it by hand:

1. Click **Analyze Resume** with no file and confirm the "Please upload your resume" error.
2. Upload a resume but leave the job description empty and confirm the "Please enter a job description" error.
3. Upload a scanned (image-only) PDF and confirm the "Could not extract enough text" error.
4. Paste the resume's own text as the job description and confirm a very high match score and zero missing skills.
5. Paste a job description for an unrelated field (for example, nursing) and confirm a low score.

## Known limitation

Skills are matched with plain substring search. This works for most skills but can produce false matches: for example, "java" is found inside "javascript". Matching on word boundaries with regular expressions would fix this. Because a single similarity number can also mislead, the app explains what the score means instead of presenting it as a hiring probability.

## Future improvements

- Word-boundary skill matching to avoid false positives such as "java" inside "javascript"
- A larger, editable skills list
- Section-level feedback (Skills, Experience, Projects)
- Unit tests for `extract_resume_text`, `find_skills`, and `calculate_match` with `pytest`

## Author

**Sai Lasya Pasupuleti**, Computer Science student at UMBC. This is an independent personal project.
[LinkedIn](https://www.linkedin.com/in/sai-pasupuleti2030/) · [GitHub](https://github.com/Sai-Lasya-Pasupuleti)
