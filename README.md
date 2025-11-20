**EduTech AI Buddy - Intelligent Educational Assistant**

An intelligent educational AI assistant that automatically analyzes student questions and provides personalized, age-appropriate responses using machine learning and LLaMA AI.

**Features:**

Smart Question Analysis: Automatically detects student's age group, subject, and intent

Personalized Responses: Tailors answers based on age and learning level

Multi-Subject Support: Science, Mathematics, Computer Science, History, English

ML-Powered: Uses Random Forest with TF-IDF for accurate classification

Real AI Responses: Integrated with Groq's LLaMA 3.1 for intelligent answers

User-Friendly: Clean Streamlit web interface

**Tech Stack:**

Machine Learning: Scikit-learn, Random Forest, TF-IDF Vectorization

Backend: Python, Pandas, NumPy, Joblib

Frontend: Streamlit

AI Model: LLaMA 3.1 via Groq API

Data Processing: Custom educational dataset with 60+ training examples

**How It Works:**

Question Input: Student asks any educational question

ML Analysis:

Predicts Age Group (5-8, 9-12, 13-15, 16-18, 19-22, 23+)

Identifies Subject (Science, Math, CS, History, English)

Detects Intent (Concept, Doubt, Explanation, Coding Help)

Prompt Construction: Creates age-appropriate prompt for LLaMA

AI Response: Gets personalized answer from LLaMA 3.1

**Project Structure:**

edutech-ai-buddy/
├── app.py                 # Main Streamlit application
├── config.py             # API configuration
├── requirements.txt      # Python dependencies
├── README.md            # Project documentation
├── screenshots/         # Application screenshots
├── notebooks/           # Jupyter notebooks for ML development
│   └── Main.ipynb
└── .gitignore          # Git ignore rules

**Quick Start:**

**Prerequisites:**
Python 3.9+
Groq API key (free at groq.com)

**Installation:**
Clone the repository
git clone https://github.com/manish-athith/Edutech-AI-Buddy.git
cd Edutech-AI-Buddy

**Install dependencies:**
pip install -r requirements.txt

Generate ML Models
Run the Jupyter notebook (notebooks/Main.ipynb) to train and save models in the 'models/' folder

**Configure API key:**
Create config.py with your Groq API key:
GROQ_API_KEY = "your_groq_api_key_here"

**Run the application:**
streamlit run app.py

**Model Performance:**

Accuracy: 95%+ on test questions

Subjects: Science, Mathematics, Computer Science, History, English

Age Groups: 6 categories from 5-8 to 23+

Training Data: 60+ carefully curated educational questions

**Author:**
Manish Choudhary

GitHub: @manish-athith

LinkedIn: https://www.linkedin.com/in/manish-choudhary110904/

Email: manish.athith@gmail.com

Acknowledgments
Groq for providing LLaMA API access

Scikit-learn for ML algorithms

Streamlit for web app framework

Open source community for educational resources

If you find this project helpful, please give it a star!
