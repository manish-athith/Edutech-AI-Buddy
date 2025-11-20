EduTech AI Buddy - Intelligent Educational Assistant
An intelligent educational AI assistant that automatically analyzes student questions and provides personalized, age-appropriate responses using machine learning and LLaMA AI.

Features
Smart Question Analysis: Automatically detects student's age group, subject, and intent

Personalized Responses: Tailors answers based on age and learning level

Multi-Subject Support: Science, Mathematics, Computer Science, History, English

ML-Powered: Uses Random Forest with TF-IDF for accurate classification

Real AI Responses: Integrated with Groq's LLaMA 3.1 for intelligent answers

User-Friendly: Clean Streamlit web interface

Tech Stack
Machine Learning: Scikit-learn, Random Forest, TF-IDF Vectorization

Backend: Python, Pandas, NumPy, Joblib

Frontend: Streamlit

AI Model: LLaMA 3.1 via Groq API

Data Processing: Custom educational dataset with 60+ training examples

How It Works
Question Input: Student asks any educational question

ML Analysis:

Predicts Age Group (5-8, 9-12, 13-15, 16-18, 19-22, 23+)

Identifies Subject (Science, Math, CS, History, English)

Detects Intent (Concept, Doubt, Explanation, Coding Help)

Prompt Construction: Creates age-appropriate prompt for LLaMA

AI Response: Gets personalized answer from LLaMA 3.1
