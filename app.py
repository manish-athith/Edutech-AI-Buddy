# app.py - ACCURATE VERSION
import streamlit as st
import joblib
import requests
from config import GROQ_API_KEY

st.set_page_config(
    page_title="EduTech AI Buddy - By Manish Choudhary", 
    layout="centered"
)

@st.cache_resource
def load_models():
    model = joblib.load('models/multi_output_model.pkl')
    tfidf = joblib.load('models/tfidf_vectorizer.pkl')
    mappings = joblib.load('models/label_mappings.pkl')
    templates = joblib.load('models/prompt_templates.pkl')
    return model, tfidf, mappings, templates

def predict_question(question, model, tfidf, mappings):
    features = tfidf.transform([question])
    pred = model.predict(features)
    return (
        mappings['age_reverse'][pred[0][0]],
        mappings['subject_reverse'][pred[0][1]], 
        mappings['intent_reverse'][pred[0][2]]
    )

def construct_prompt(question, age, subject, intent, templates):
    """Construct accurate prompt"""
    try:
        template = templates[intent][age]
        
        # Extract main concept
        words = question.lower().split()
        ignore_words = ['what', 'why', 'how', 'explain', 'tell', 'show', 'write', 'create', 'about']
        key_concepts = [word for word in words if len(word) > 3 and word not in ignore_words]
        concept = key_concepts[0] if key_concepts else "this topic"
        
        # Fill template based on intent
        if intent in ['concept', 'explanation']:
            prompt = template.format(concept=concept, topic=concept, age=age.split('-')[0])
        elif intent == 'doubt':
            prompt = template.format(question=question, age=age.split('-')[0])
        elif intent == 'coding_help':
            prompt = template.format(topic=concept, age=age.split('-')[0])
        else:
            prompt = f"Answer this {subject} question for a {age} student: {question}"
            
        return prompt
        
    except:
        return f"Answer this {subject} question appropriately for a {age} student: {question}"

def get_llama_response(prompt, api_key):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    data = {
        "messages": [{"role": "user", "content": prompt}],
        "model": "llama-3.1-8b-instant",
        "max_tokens": 800,
        "temperature": 0.7
    }
    response = requests.post(url, json=data, headers=headers, timeout=30)
    return response.json()['choices'][0]['message']['content']

def main():
    st.title("🎓 EduTech AI Buddy")
    st.write("**Created by Manish Choudhary**")
    
    model, tfidf, mappings, templates = load_models()
    
    question = st.text_area("Ask your educational question:", height=100,
                           placeholder="Examples:\n• When did World War 2 happen?\n• Explain chemical reactions\n• How to write Python code?\n• Explain algebra")
    
    if st.button("Get Accurate AI Response") and question:
        with st.spinner("Analyzing..."):
            # Predict
            age, subject, intent = predict_question(question, model, tfidf, mappings)
            
            # Show predictions
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Age Group", age)
            with col2:
                st.metric("Subject", subject)
            with col3:
                st.metric("Intent", intent)
            
            # Construct prompt
            prompt = construct_prompt(question, age, subject, intent, templates)
            
            # Show prompt
            with st.expander("View AI Prompt"):
                st.text_area("Prompt:", prompt, height=80)
            
            # Get response
            response = get_llama_response(prompt, GROQ_API_KEY)
            
            st.subheader("AI Response:")
            st.write(response)

if __name__ == "__main__":
    main()