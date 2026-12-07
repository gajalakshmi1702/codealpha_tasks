import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="FAQ Chatbot", page_icon="🤖")
st.title("🤖 CodeAlpha FAQ Chatbot")
st.write("CodeAlpha AI Internship - Task 2")

# Questions & Answers Dataset
faqs = {
    "What is CodeAlpha?": "CodeAlpha is a leading software development company offering internships in emerging technologies like AI and Python.",
    "How many tasks are required for the certificate?": "You must complete a minimum of 2 or 3 tasks to be eligible for the completion certificate.",
    "Where should I upload my code?": "You must upload your complete source code to a public GitHub repository named CodeAlpha_ProjectName.",
    "Is a video explanation mandatory?": "Yes, you must post a video explanation of your project on LinkedIn along with the GitHub repository link.",
    "How do I submit my completed tasks?": "You need to submit your completed tasks using the official submission form shared in your WhatsApp group.",
    "What perks do we get in this internship?": "Interns receive an Offer Letter, QR Verified Completion Certificate, Unique ID Certificate, and Letter of Recommendation based on performance."
}

questions = list(faqs.keys())
answers = list(faqs.values())

# Vectorize FAQ questions
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

# Show sample questions for easy testing
with st.expander("💡 Sample Questions (Idha maari kelunga)"):
    for q in questions:
        st.write(f"- {q}")

# User Input
user_query = st.text_input("Ungal kelviyai inge type pannunga (Ask a question):")

if st.button("Ask Chatbot") or user_query:
    if user_query.strip():
        user_vec = vectorizer.transform([user_query])
        similarities = cosine_similarity(user_vec, question_vectors)
        best_match_idx = similarities.argmax()

        if similarities[0][best_match_idx] > 0.2:
            st.success(f"**Chatbot:** {answers[best_match_idx]}")
        else:
            st.warning("**Chatbot:** Sorry, idhukkaana answer enkitta illa. Sample questions-la irukura maari vera kelvi kelunga.")
    else:
        st.info("Please edhaavadhu question type pannunga.")
