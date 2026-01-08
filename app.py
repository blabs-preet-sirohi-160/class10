import streamlit as st
import pickle
import numpy as np
import pandas as pd
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Class 10 Math Question Paper Generator",
    page_icon="📐",
    layout="wide"
)

# Custom CSS for simple dark theme
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Dark background */
    .main {
        background: #0f0f0f;
    }
    
    .stApp {
        background: #0f0f0f;
    }
    
    /* Override Streamlit defaults */
    .stApp > header {
        background-color: transparent;
    }
    
    /* Header styling */
    .header-container {
        background: rgba(30, 30, 30, 0.8);
        border: 1px solid rgba(100, 100, 100, 0.2);
        padding: 30px;
        border-radius: 12px;
        margin-bottom: 25px;
        text-align: center;
    }
    
    .header-title {
        color: #ffffff;
        font-size: 36px;
        font-weight: 600;
        margin-bottom: 8px;
    }
    
    .header-subtitle {
        color: #888888;
        font-size: 16px;
        margin-top: 8px;
        font-weight: 400;
    }
    
    /* Simple card */
    .card {
        background: rgba(30, 30, 30, 0.6);
        border: 1px solid rgba(100, 100, 100, 0.2);
        padding: 24px;
        border-radius: 10px;
        margin: 15px 0;
    }
    
    /* Question cards */
    .question-card {
        background: rgba(30, 30, 30, 0.8);
        border: 1px solid rgba(100, 100, 100, 0.3);
        padding: 20px;
        border-radius: 8px;
        margin: 12px 0;
        transition: all 0.2s ease;
    }
    
    .question-card:hover {
        background: rgba(40, 40, 40, 0.8);
        border-color: rgba(120, 120, 120, 0.4);
    }
    
    /* Simple difficulty badges */
    .difficulty-badge-easy {
        background: rgba(100, 100, 100, 0.3);
        color: #cccccc;
        padding: 6px 14px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 500;
        display: inline-block;
    }
    
    .difficulty-badge-medium {
        background: rgba(120, 120, 120, 0.3);
        color: #dddddd;
        padding: 6px 14px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 500;
        display: inline-block;
    }
    
    .difficulty-badge-hard {
        background: rgba(140, 140, 140, 0.3);
        color: #eeeeee;
        padding: 6px 14px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 500;
        display: inline-block;
    }
    
    /* Simple buttons */
    .stButton>button {
        background: rgba(80, 80, 200, 0.8);
        color: white;
        font-size: 15px;
        font-weight: 500;
        padding: 12px 28px;
        border-radius: 8px;
        border: none;
        transition: all 0.2s ease;
        width: 100%;
    }
    
    .stButton>button:hover {
        background: rgba(90, 90, 210, 0.9);
    }
    
    /* Simple stat cards */
    .stat-card {
        background: rgba(30, 30, 30, 0.8);
        border: 1px solid rgba(100, 100, 100, 0.3);
        color: white;
        padding: 20px;
        border-radius: 8px;
        text-align: center;
    }
    
    .stat-number {
        font-size: 32px;
        font-weight: 600;
        margin: 10px 0;
        color: #ffffff;
    }
    
    .stat-label {
        font-size: 12px;
        color: #888888;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Prediction result */
    .prediction-result {
        background: rgba(30, 30, 30, 0.8);
        border: 1px solid rgba(100, 100, 100, 0.3);
        padding: 30px;
        border-radius: 10px;
        text-align: center;
        margin: 20px 0;
    }
    
    /* Simple tags */
    .topic-tag {
        background: rgba(80, 80, 200, 0.2);
        color: #aaaaff;
        border: 1px solid rgba(80, 80, 200, 0.3);
        padding: 5px 12px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 500;
        display: inline-block;
        margin: 5px 5px 5px 0;
    }
    
    .marks-badge {
        background: rgba(100, 100, 100, 0.2);
        color: #cccccc;
        border: 1px solid rgba(100, 100, 100, 0.3);
        padding: 5px 12px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 500;
        display: inline-block;
    }
    
    /* Streamlit widget overrides */
    .stTextArea textarea {
        background: rgba(30, 30, 30, 0.8) !important;
        border: 1px solid rgba(100, 100, 100, 0.3) !important;
        border-radius: 8px !important;
        color: #ffffff !important;
        font-size: 14px !important;
    }
    
    .stTextArea textarea:focus {
        border-color: rgba(80, 80, 200, 0.5) !important;
    }
    
    .stSelectbox > div > div {
        background: rgba(30, 30, 30, 0.8) !important;
        border: 1px solid rgba(100, 100, 100, 0.3) !important;
        border-radius: 8px !important;
        color: #ffffff !important;
    }
    
    .stNumberInput > div > div > input {
        background: rgba(30, 30, 30, 0.8) !important;
        border: 1px solid rgba(100, 100, 100, 0.3) !important;
        border-radius: 8px !important;
        color: #ffffff !important;
    }
    
    .stSlider > div > div > div {
        background: rgba(100, 100, 100, 0.3) !important;
    }
    
    .stSlider > div > div > div > div {
        background: rgba(80, 80, 200, 0.8) !important;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(30, 30, 30, 0.6);
        border: 1px solid rgba(100, 100, 100, 0.3);
        border-radius: 8px;
        color: #888888;
        padding: 10px 20px;
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        background: rgba(80, 80, 200, 0.3);
        color: white;
        border-color: rgba(80, 80, 200, 0.5);
    }
    
    /* Text colors */
    h1, h2, h3, h4, h5, h6, p, span, div, label {
        color: #ffffff !important;
    }
    
    .stMarkdown {
        color: #e5e5e5 !important;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(30, 30, 30, 0.6) !important;
        border: 1px solid rgba(100, 100, 100, 0.3) !important;
        border-radius: 8px !important;
        color: #ffffff !important;
    }
    
    /* Download button */
    .stDownloadButton > button {
        background: rgba(60, 60, 180, 0.8) !important;
        color: white !important;
        border: none !important;
    }
    
    .stDownloadButton > button:hover {
        background: rgba(70, 70, 190, 0.9) !important;
    }
    
    /* Messages */
    .stSuccess {
        background: rgba(80, 80, 200, 0.1) !important;
        border: 1px solid rgba(80, 80, 200, 0.3) !important;
        color: #aaaaff !important;
    }
    
    .stWarning {
        background: rgba(100, 100, 100, 0.1) !important;
        border: 1px solid rgba(100, 100, 100, 0.3) !important;
        color: #cccccc !important;
    }
    
    .stError {
        background: rgba(100, 100, 100, 0.1) !important;
        border: 1px solid rgba(100, 100, 100, 0.3) !important;
        color: #cccccc !important;
    }
    
    .stInfo {
        background: rgba(80, 80, 200, 0.1) !important;
        border: 1px solid rgba(80, 80, 200, 0.3) !important;
        color: #aaaaff !important;
    }
    </style>
""", unsafe_allow_html=True)

# Load resources
@st.cache_resource
def load_model():
    """Load the trained model and vectorizer"""
    try:
        with open('question_paper_model(1).pkl', 'rb') as f:
            model_data = pickle.load(f)
        return model_data
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None

@st.cache_data
def load_question_bank():
    """Load the question bank CSV"""
    try:
        df = pd.read_csv('question_bank(1).csv')
        return df
    except Exception as e:
        st.error(f"Error loading question bank: {str(e)}")
        return None

# Feature engineering for prediction
def extract_features(question, marks):
    """Extract features from question text"""
    question_lower = question.lower()
    
    word_count = len(question.split())
    char_count = len(question)
    has_prove = 1 if ("prove" in question_lower or "show that" in question_lower) else 0
    has_find = 1 if ("find" in question_lower or "calculate" in question_lower) else 0
    has_define = 1 if ("define" in question_lower or "what is" in question_lower) else 0
    has_explain = 1 if ("explain" in question_lower or "why" in question_lower) else 0
    has_express = 1 if "express" in question_lower else 0
    is_mcq = 1 if "(a)" in question_lower else 0
    
    return {
        'word_count': word_count,
        'char_count': char_count,
        'has_prove': has_prove,
        'has_find': has_find,
        'has_define': has_define,
        'has_explain': has_explain,
        'has_express': has_express,
        'is_mcq': is_mcq
    }

def predict_difficulty(question, marks, model_data):
    """Predict difficulty level of a question"""
    features = extract_features(question, marks)
    
    # Get TF-IDF features
    tfidf_features = model_data['vectorizer'].transform([question]).toarray()
    
    # Create numeric features
    numeric_features = np.array([[
        features['word_count'],
        features['char_count'],
        marks,
        features['has_prove'],
        features['has_find'],
        features['has_define'],
        features['has_explain'],
        features['has_express'],
        features['is_mcq']
    ]])
    
    # Combine and predict
    X = np.hstack([tfidf_features, numeric_features])
    prediction = model_data['model'].predict(X)[0]
    
    difficulty_map = {1: "Easy", 2: "Medium", 3: "Hard"}
    return difficulty_map.get(prediction, "Unknown"), features

def generate_question_paper(df, num_easy, num_medium, num_hard, topic_filter=None):
    """Generate question paper based on difficulty requirements"""
    if topic_filter and topic_filter != "All Topics":
        df = df[df['topic'] == topic_filter]
    
    # Sample questions by difficulty
    easy_questions = df[df['difficulty'] == 1].sample(n=min(num_easy, len(df[df['difficulty'] == 1])), random_state=42) if num_easy > 0 else pd.DataFrame()
    medium_questions = df[df['difficulty'] == 2].sample(n=min(num_medium, len(df[df['difficulty'] == 2])), random_state=42) if num_medium > 0 else pd.DataFrame()
    hard_questions = df[df['difficulty'] == 3].sample(n=min(num_hard, len(df[df['difficulty'] == 3])), random_state=42) if num_hard > 0 else pd.DataFrame()
    
    # Combine all questions
    selected_questions = pd.concat([easy_questions, medium_questions, hard_questions], ignore_index=True)
    
    return selected_questions

# Main app
def main():
    # Header
    st.markdown("""
        <div class="header-container">
            <h1 class="header-title">📐 Class 10 Mathematics Question Paper Generator</h1>
            <p class="header-subtitle">Real Numbers • Generate Papers & Predict Difficulty</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Load resources
    model_data = load_model()
    question_bank = load_question_bank()
    
    if model_data is None or question_bank is None:
        st.error("Failed to load required resources. Please check your files.")
        return
    
    # Display statistics
    st.markdown('<div class="card">', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-label">Total Questions</div>
                <div class="stat-number">{len(question_bank)}</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        easy_count = len(question_bank[question_bank['difficulty'] == 1])
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-label">Easy Questions</div>
                <div class="stat-number">{easy_count}</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        medium_count = len(question_bank[question_bank['difficulty'] == 2])
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-label">Medium Questions</div>
                <div class="stat-number">{medium_count}</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        hard_count = len(question_bank[question_bank['difficulty'] == 3])
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-label">Hard Questions</div>
                <div class="stat-number">{hard_count}</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Tabs for different functionalities
    tab1, tab2 = st.tabs(["📄 Generate Question Paper", "🔮 Predict Difficulty"])
    
    # TAB 1: Generate Question Paper
    with tab1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🎯 Configure Your Question Paper")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Get unique topics
            topics = ["All Topics"] + sorted(question_bank['topic'].unique().tolist())
            topic_filter = st.selectbox(
                "📚 Filter by Topic (Optional)",
                topics,
                help="Select a specific topic or choose 'All Topics'"
            )
        
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            if topic_filter != "All Topics":
                filtered_count = len(question_bank[question_bank['topic'] == topic_filter])
                st.info(f"📊 {filtered_count} questions available")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Number inputs
        col1, col2, col3 = st.columns(3)
        
        with col1:
            num_easy = st.number_input(
                "🟢 Easy Questions",
                min_value=0,
                max_value=20,
                value=3,
                help=f"Available: {easy_count} easy questions"
            )
        
        with col2:
            num_medium = st.number_input(
                "🟡 Medium Questions",
                min_value=0,
                max_value=20,
                value=4,
                help=f"Available: {medium_count} medium questions"
            )
        
        with col3:
            num_hard = st.number_input(
                "🔴 Hard Questions",
                min_value=0,
                max_value=20,
                value=3,
                help=f"Available: {hard_count} hard questions"
            )
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Generate button
        if st.button("🎲 Generate Question Paper", key="generate"):
            if num_easy + num_medium + num_hard == 0:
                st.warning("⚠️ Please select at least one question!")
            else:
                with st.spinner("Generating your question paper..."):
                    questions = generate_question_paper(
                        question_bank,
                        num_easy,
                        num_medium,
                        num_hard,
                        topic_filter
                    )
                    
                    if len(questions) > 0:
                        st.success(f"✅ Generated {len(questions)} questions successfully!")
                        
                        # Display paper header
                        st.markdown('<div class="card">', unsafe_allow_html=True)
                        st.markdown(f"""
                            <div style="text-align: center; padding: 20px;">
                                <h2 style="color: #ffffff;">Class 10 Mathematics</h2>
                                <h3 style="color: #cccccc;">Chapter: Real Numbers</h3>
                                <p style="color: #999999;">Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
                                <p style="color: #999999;">Total Questions: {len(questions)} | Total Marks: {questions['marks'].sum()}</p>
                            </div>
                        """, unsafe_allow_html=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                        # Display questions
                        for idx, row in questions.iterrows():
                            difficulty_class = {
                                1: "easy",
                                2: "medium",
                                3: "hard"
                            }.get(row['difficulty'], "easy")
                            
                            difficulty_text = {
                                1: "Easy",
                                2: "Medium",
                                3: "Hard"
                            }.get(row['difficulty'], "Unknown")
                            
                            st.markdown(f"""
                                <div class="question-card">
                                    <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 15px;">
                                        <div>
                                            <span style="font-weight: 600; color: #aaaaff; font-size: 15px;">Q{idx + 1}.</span>
                                            <span class="topic-tag">{row['topic']}</span>
                                            <span class="marks-badge">{row['marks']} marks</span>
                                        </div>
                                        <span class="difficulty-badge-{difficulty_class}">{difficulty_text}</span>
                                    </div>
                                    <p style="font-size: 16px; color: #e5e7eb; line-height: 1.6; margin: 0;">
                                        {row['question']}
                                    </p>
                                </div>
                            """, unsafe_allow_html=True)
                        
                        # Download option
                        st.markdown('<div class="card">', unsafe_allow_html=True)
                        csv = questions.to_csv(index=False)
                        st.download_button(
                            label="📥 Download Question Paper (CSV)",
                            data=csv,
                            file_name=f"question_paper_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                            mime="text/csv",
                            use_container_width=True
                        )
                        st.markdown('</div>', unsafe_allow_html=True)
                    else:
                        st.error("❌ Not enough questions available for the selected criteria!")
    
    # TAB 2: Predict Difficulty
    with tab2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🔍 Analyze Question Difficulty")
        
        # Question input
        question_text = st.text_area(
            "Question Text",
            placeholder="Enter your question here...",
            height=150,
            help="Type or paste the question you want to analyze"
        )
        
        # Marks input
        marks = st.slider(
            "Marks Allocated",
            min_value=1,
            max_value=5,
            value=3,
            help="Select the marks for this question"
        )
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Predict button
        if st.button("🔮 Predict Difficulty", key="predict"):
            if not question_text.strip():
                st.warning("⚠️ Please enter a question to analyze!")
            else:
                with st.spinner("Analyzing question..."):
                    difficulty, features = predict_difficulty(question_text, marks, model_data)
                    
                    # Display result
                    st.markdown('<div class="card prediction-result">', unsafe_allow_html=True)
                    
                    if difficulty == "Easy":
                        st.markdown("### Predicted Difficulty")
                        st.markdown('<p style="font-size: 42px; font-weight: 600; color: #ffffff; margin: 20px 0;">EASY</p>', unsafe_allow_html=True)
                        st.markdown("This question is relatively simple and straightforward.")
                    elif difficulty == "Medium":
                        st.markdown("### Predicted Difficulty")
                        st.markdown('<p style="font-size: 42px; font-weight: 600; color: #ffffff; margin: 20px 0;">MEDIUM</p>', unsafe_allow_html=True)
                        st.markdown("This question requires moderate understanding and effort.")
                    elif difficulty == "Hard":
                        st.markdown("### Predicted Difficulty")
                        st.markdown('<p style="font-size: 42px; font-weight: 600; color: #ffffff; margin: 20px 0;">HARD</p>', unsafe_allow_html=True)
                        st.markdown("This question is challenging and requires deep understanding.")
                    
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Show features
                    with st.expander("📊 View Extracted Features"):
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            st.metric("Word Count", features['word_count'])
                            st.metric("Character Count", features['char_count'])
                            st.metric("Marks", marks)
                        
                        with col2:
                            st.metric("Has 'Prove'", "✓" if features['has_prove'] else "✗")
                            st.metric("Has 'Find'", "✓" if features['has_find'] else "✗")
                            st.metric("Has 'Define'", "✓" if features['has_define'] else "✗")
                        
                        with col3:
                            st.metric("Has 'Explain'", "✓" if features['has_explain'] else "✗")
                            st.metric("Has 'Express'", "✓" if features['has_express'] else "✗")
                            st.metric("Is MCQ", "✓" if features['is_mcq'] else "✗")

if __name__ == "__main__":
    main()
