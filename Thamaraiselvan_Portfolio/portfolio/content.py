"""Edit this file to update the site. No need to touch app.py."""

NAME = "Thamaraiselvan V"
EMAIL = "tamaraiselvan2003@gmail.com"
PHONE = "6385430180"          # set to "" to hide from the public site
LOCATION = "Dharmapuri, Tamil Nadu"
GITHUB = "https://github.com/thamaraiselvan21ai"
LINKEDIN = "https://www.linkedin.com/in/thamaraiselvan21ai/"   

ROLES = ["AI/ML Engineer", "RAG & Agent Builder", "Data Scientist", "Python Developer"]

ABOUT = ("B.Tech graduate in Artificial Intelligence and Data Science with a foundation in Python, "
         "data analysis, machine learning and deep learning. I build practical, data-driven solutions: "
         "from regression models and dashboards to multi-modal RAG agents.")

# ---- PROJECT LINKS: paste URLs between the quotes. Empty = "link coming soon" ----
PROJECTS = [
    {"title": "Multi-Modal RAG Agent", "tag": "GenAI", "icon": "🧠", "when": "May – Jul 2026",
     "points": ["LangGraph pipeline handling text, audio and image inputs",
                "Groq for generation, speech-to-text, text-to-speech and vision",
                "FAISS retrieval, dynamic node routing and error handling, deployed on Streamlit"],
     "stack": ["LangGraph", "RAG", "FAISS", "Groq", "Streamlit"],
     "flow": ["Text / Audio / Image", "Router", "FAISS", "Groq LLM", "Answer / Speech"],
     "github": "", "demo": ""},
    {"title": "Computerized Adaptive Test", "tag": "Machine Learning", "icon": "🎯", "when": "Jul 2024 – Apr 2025",
     "points": ["Adaptive engine that adjusts question difficulty to each response",
                "Scoring system with instant feedback",
                "Dashboards showing strengths and improvement areas"],
     "stack": ["Python", "Machine Learning", "MLOps"],
     "flow": ["Question", "Response", "Score", "Adjust difficulty"],
     "github": "", "demo": ""},
    {"title": "IPL Dashboard", "tag": "Analytics", "icon": "🏏", "when": "Apr 2024",
     "points": ["Interactive player and team performance insights",
                "Visualizations for team strategy and match analysis"],
     "stack": ["Dashboard", "Data Visualization"],
     "flow": ["Match data", "Cleaning", "Visuals", "Insights"],
     "github": "", "demo": ""},
    # Restaurant quality prediction is in your resume summary
    {"title": "Restaurant Quality Prediction", "tag": "Machine Learning", "icon": "🍽️", "when": "Academic project",
     "points": ["Predicts restaurant quality with an Extra Trees Regressor"],
     "stack": ["Scikit-learn", "Extra Trees"],
     "flow": ["Data", "Features", "Extra Trees", "Prediction"],
     "github": "", "demo": ""},
]

SKILLS = {
    "Languages & Data": ["Python", "SQL", "NumPy", "Pandas"],
    "ML & Deep Learning": ["Machine Learning", "Scikit-learn", "Deep Learning", "TensorFlow", "Keras"],
    "GenAI": ["NLP", "LLM", "RAG", "AI Agents", "LangGraph", "FAISS", "Groq"],
    "Vision": ["YOLO", "OpenCV"],
    "Viz & Tools": ["Power BI", "Tableau", "Streamlit", "GitHub", "API", "HTML", "CSS", "Canva"],
}

# Shown as a LEARNING ROADMAP, not as current skills.
# Change status to "Learning" or "Learned" as you progress.
ROADMAP = [
    ("Agent protocols", "MCP · Agent2Agent (A2A)", "Connect agents to tools and to each other", "Up next"),
    ("Context engineering", "Memory · GraphRAG · Rerankers", "Give models the right information", "Up next"),
    ("Evals & observability", "Ragas · DeepEval · Langfuse · LangSmith", "Measure and trace LLM quality", "Up next"),
    ("Production serving", "FastAPI · Docker · vLLM", "Ship models as fast, reliable APIs", "Planned"),
    ("Fine-tuning", "LoRA · QLoRA · Hugging Face", "Adapt open models to a domain", "Planned"),
    ("Data & safety", "Qdrant · pgvector · Guardrails", "Scalable retrieval and safer outputs", "Planned"),
]

EXPERIENCE = [("Data Scientist Intern", "GWC Data.ai", "Jan – Apr 2026",
    ["Machine learning models for prediction and classification with NumPy and Pandas",
     "Mini projects with YOLO and OpenCV",
     "Hands-on work with NLP, LLMs, agents and RAG"])]

EDUCATION = [
    ("B.Tech, AI & Data Science", "Karpagam College of Engineering, Coimbatore", "2021 – 2025"),
    ("HSC", "Sri Vijay Vidyalaya Higher Secondary School, Dharmapuri", "2020 – 2021"),
    ("SSLC", "Carmel Matriculation School, Dharmapuri", "2018 – 2019"),
]

CERTS = [("Associate Data Analyst in Python", "DataCamp"), ("Data Science using Python", "NPTEL"),
         ("Machine Learning with Python", "freeCodeCamp"), ("Python Full Stack with Data Science", "PySpiders")]
