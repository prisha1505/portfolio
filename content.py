"""All the text on the portfolio. Edit here, then run:  python build.py"""

NAME = "Priyanshi"
ROLE = "Data scientist and AI engineer"
INTRO = (
    "I build LLM and NLP pipelines that turn interviews, surveys and social posts "
    "into insights people can act on."
)

# Labels on the hero artwork: what goes in, what comes out
INPUTS = ["Audio", "Surveys", "Social"]
OUTPUTS = ["Insights", "Tables", "Decks"]

FACTS = [
    ("1M+", "text entries analysed each month"),
    ("100+", "hours of audio and video processed"),
    ("30+", "languages covered by translation"),
    ("40%", "less manual work through AI workflows"),
]

# art: voice, web, people, table, vectors or graph (drawn in build.py)
def project(title, art, summary, about, did, flow, stack):
    return dict(title=title, art=art, summary=summary, about=about, did=did, flow=flow, stack=stack)


PROJECTS = [
    project("Interview analysis", "voice", "Turning recorded conversations into research insights",
       ["Research interviews take hours to transcribe, translate and summarise. This work uses AI to shorten the path from a recording to a clear report."],
       ["Worked with speech-to-text, speaker separation and translation", "Applied NLP to find sentiment, emotions, topics and themes", "Used language models to draft structured insights and presentations"],
       ["Recording", "Transcript", "Translation", "Themes and sentiment", "Report"],
       ["Python", "LLMs", "Speech-to-text", "NLP"]),
    project("Social listening", "web", "Understanding what people say online",
       ["Public posts and comments hold useful opinions, but they are scattered and noisy. This work collects them, keeps what is relevant and shows the main themes."],
       ["Engineered web data collection pipelines", "Filtered content by relevance using text embeddings", "Applied sentiment analysis, topic categorisation and multilingual translation"],
       ["Research question", "Collect public posts", "Filter for relevance", "Translate", "Find themes"],
       ["Python", "Web scraping", "NLP", "LLMs", "Streamlit"]),
    project("Synthetic data generation", "people", "Realistic data that follows the rules",
       ["Synthetic data is only useful when it is consistent. This work combines language models with rule-based checks to produce coherent, valid records."],
       ["Designed pipelines that generate high-quality synthetic data", "Combined LLM output with logic checks and correction", "Improved speed with asynchronous processing"],
       ["Define structure", "Generate", "Check rules", "Correct", "Validate"],
       ["Python", "LLMs", "Asyncio", "Pydantic"]),
    project("Survey data pipelines", "table", "From raw responses to analysis-ready tables",
       ["Survey data arrives in many formats and needs careful preparation. This work automates cleaning, structuring and tabulation."],
       ["Developed automated ETL and data validation workflows", "Worked on cross-tabulation and statistical testing", "Used topic modelling to organise open-ended answers"],
       ["Ingest", "Validate and clean", "Structure", "Tabulate", "Report"],
       ["Python", "Pandas", "PostgreSQL", "Airflow"]),
    project("Conversational data assistant", "vectors", "Asking questions of data in plain language",
       ["Not everyone who needs an answer knows how a dataset is organised. This assistant lets people ask in their own words."],
       ["Connected an LLM to analysis tools through function calling", "Used semantic search to match questions to the right data", "Supported follow-up questions with conversation memory"],
       ["Question", "Understand intent", "Find the right data", "Calculate", "Answer"],
       ["Python", "LLMs", "Function calling", "Semantic search"]),
    project("Test data API", "graph", "Valid sample data for testing questionnaires",
       ["Questionnaires with branching logic are hard to test by hand. This service produces sample responses that follow valid routes."],
       ["Worked on graph-based logic and condition checks", "Added exports for common analysis tools", "Integrated the generator into an API"],
       ["Read structure", "Build graph", "Find valid routes", "Generate", "Export"],
       ["Python", "FastAPI", "Graph logic", "Pandas"]),
]

ABOUT = [
    "I work on the systems between raw research data and the decision someone makes with it. That covers collecting and cleaning the data, applying language models where they help, and building the pipelines and APIs that make it dependable.",
    "I have a degree in artificial intelligence and data science, and work at BioBrain Insights in Gurugram, where I received the Outstanding Contribution Award for consistent performance, ownership and impact.",
]

# (area, how I use it, tools and techniques)
SKILLS = [
    ("LLM engineering", "Prompts that return validated, structured data instead of loose text, so the next step in a pipeline can rely on them. Long inputs are split by token count, and prompt caching and usage logs keep cost visible.",
     ["OpenAI API", "Gemini", "Claude", "DeepSeek", "LangChain", "Structured outputs", "JSON Schema", "Pydantic", "Function calling", "Prompt engineering", "Prompt caching", "Token budgeting"]),
    ("Agents and conversational AI", "Assistants that choose the right tool for a request, keep conversation memory, and work on real data rather than guessing.",
     ["Tool selection", "Conversation memory", "Persona modelling", "Claude Agent SDK", "JSON Patch", "Streamlit"]),
    ("NLP and text analytics", "Turning open-ended answers and posts into topics, themes, sentiment and entities, with checks for gibberish, profanity and repeated answers.",
     ["Topic modelling", "Theme mapping", "Sentiment and emotion", "Named entity recognition", "Zero-shot classification", "KeyBERT", "spaCy", "NLTK", "Transformers", "Language detection"]),
    ("Embeddings and semantic search", "Matching by meaning: filtering posts against an objective, merging duplicate topics, and finding the survey question a person is asking about.",
     ["Sentence Transformers", "MPNet", "BGE", "Cosine similarity", "Similarity thresholds", "Semantic deduplication", "Fuzzy matching"]),
    ("Speech, vision and media", "Converting recordings into analysable data, with speakers separated, languages routed to a suitable service and facial emotions linked to timestamps.",
     ["AssemblyAI", "Sarvam AI", "Google Speech-to-Text", "Speechmatics", "Speaker diarization", "AWS Rekognition", "OpenCV", "MoviePy"]),
    ("Statistics and survey analysis", "Cross-tabulation with significance testing, weighting and rebasing, for question types from single choice to 3D grids.",
     ["Z-tests", "T-tests", "Weighted statistics", "Cross-tabulation", "Netting", "Quota allocation", "statsmodels", "SciPy", "SPSS"]),
    ("Synthetic data and rule engines", "Generating data that obeys complex rules by combining LLM answers with deterministic logic, graph traversal and repeated validation.",
     ["Logic parsing", "Condition evaluation", "Directed graphs", "Depth-first search", "NetworkX", "Constraint checking", "Audit logging"]),
    ("Data engineering", "Modular, configuration-driven pipelines with scheduled runs, status tracking and fast processing of large files.",
     ["Airflow", "Pandas", "NumPy", "DuckDB", "Parquet", "PyArrow", "PostgreSQL", "SQLAlchemy", "Schema generation", "XML parsing"]),
    ("Data collection", "Gathering public data from social and retail platforms through APIs and scrapers, while handling rate limits, pagination and date ranges.",
     ["Apify", "Tavily", "Reddit API", "YouTube Data API", "Beautiful Soup", "aiohttp"]),
    ("Backend, concurrency and testing", "APIs and workers that handle long jobs, with controlled concurrency, retries and caching around external services.",
     ["FastAPI", "Asyncio", "Semaphores", "Retry with backoff", "Redis", "Celery", "Ray", "JWT", "Playwright"]),
    ("Cloud, delivery and reporting", "Deploying services and delivering results as polished presentations, spreadsheets and analysis files.",
     ["AWS", "Azure Blob Storage", "Azure DevOps", "Docker", "Git", "python-pptx", "OpenPyXL", "Matplotlib", "Word clouds"]),
    ("Also in my toolkit", "Languages, frameworks and platforms from my studies, certifications and other work.",
     ["Python", "C++", "SQL", "PyTorch", "TensorFlow", "Scikit-learn", "YOLOv8", "FAISS", "RAG", "LangGraph", "vLLM", "Ollama", "MLflow", "Spark", "Snowflake", "Tableau", "GCP", "Azure ML Studio"]),
]

EXPERIENCE = [
    {
        "title": "Data Scientist",
        "place": "BioBrain Insights (Tooliqa Innovations LLP), Gurugram",
        "dates": "Feb 2025 to present",
        "about": "I develop AI and data solutions for market research, from data collection and modelling to deployment and reporting.",
        "points": [
            ("LLM solutions", "Fine-tuned LLM solutions and automated ETL pipelines running on more than a million records."),
            ("Deployment", "Containerised ML models with Docker and deployed scalable, real-time inference through FastAPI on AWS."),
            ("Synthetic data", "Designed and built pipelines that generate high-quality synthetic data for analytics workflows."),
            ("Data quality", "Developed automated correction and validation workflows that improve consistency across large datasets."),
            ("Speech and text analytics", "Applied speech-to-text, translation, sentiment, topic modelling and semantic search to research data."),
            ("Collaboration", "Worked with engineering and analytics teams to turn business requirements into production-ready solutions."),
        ],
    },
    {
        "title": "Data Science Intern",
        "place": "Learn and Build, Jaipur",
        "dates": "Jul 2023 to Sep 2023",
        "about": "I analysed large datasets and built machine learning models using Python, MySQL and statistics.",
        "points": [
            ("Modelling", "Implemented ML models that raised operational efficiency by 30% and accuracy by 25%."),
            ("Optimisation", "Improved model accuracy by 30% through feature engineering and hyperparameter tuning."),
        ],
    },
]

LEARNING = [
    ("Education", [
        ("B.Tech, Artificial Intelligence and Data Science", "Poornima Institute of Engineering and Technology, Jaipur. CGPA 8.38. Nov 2021 to May 2025"),
        ("Senior Secondary, RBSE", "A.K.M. Sr. Sec. School, Bharatpur. 92.40%. May 2019 to Jul 2020"),
    ]),
    ("Certifications", [
        ("Oracle AI Vector Search Certified Professional", "Mar 2025"),
        ("Microsoft Fabric Analytics Engineer Associate (DP-600)", "Dec 2024"),
        ("Google IT Automation with Python", "Mar to Jun 2024"),
        ("Data Analytics with Python, NPTEL", "Jan to Apr 2024"),
    ]),
    ("Publications", [
        ("Exploring Cross-Linguistic Transfer Learning for Real-Time Diagnosis Support", "International Journal of Progressive Research in Engineering Management and Science, Dec 2024"),
        ("Manipulation and Manufacture of Materials with Nanotechnology", "International Conference of Smart Innovation for Society, May 2022"),
    ]),
    ("Workshops", [
        ("Digital Transformation to Industry 5.0", "NIT Silchar, Jul 2024"),
        ("AI Techniques for Mechanical and Aerospace Systems", "NIT Rourkela, Sep 2023"),
        ("AI and ML for Engineering and Biomedical Applications", "NIT Warangal, Aug 2023"),
    ]),
    ("Awards", [
        ("Outstanding Contribution Award", "BioBrain Insights, for consistent high performance, ownership and impact on key initiatives"),
        ("Kalibai Bheel Medhavi Chatra Yojana", "Government of Rajasthan, Dec 2022"),
        ("Gargi Award", "Government of Rajasthan, Feb 2018 and Feb 2020"),
    ]),
    ("Memberships", [
        ("Indian Society for Technical Education", "Member"),
        ("Google Cloud Innovators", "Member"),
        ("Google’s Women Techmakers", "Member"),
    ]),
]

CONTACT = "Have a role, a project or a question about data and AI? I’d love to hear from you."
LINKS = [
    ("LinkedIn", "https://www.linkedin.com/in/priyanshi-6943a4235/"),
    ("GitHub", "https://github.com/prisha1505"),
    ("LeetCode", "https://leetcode.com/prisha1505/"),
]

# Emoji shown before each heading. Delete a line to remove that emoji.
EMOJI = {
    "1M+": "💬", "100+": "🎧", "30+": "🌍", "40%": "⚡",
    "Interview analysis": "🎙️", "Social listening": "🌐", "Synthetic data generation": "🧬", "Survey data pipelines": "🧱", "Conversational data assistant": "🤖", "Test data API": "🎲",
    "LLM engineering": "✨", "Agents and conversational AI": "🤖", "NLP and text analytics": "📝",
    "Embeddings and semantic search": "🔍", "Speech, vision and media": "🎬", "Statistics and survey analysis": "📊",
    "Synthetic data and rule engines": "🧪", "Data engineering": "🛠️", "Data collection": "🧲",
    "Backend, concurrency and testing": "⚙️", "Cloud, delivery and reporting": "☁️", "Also in my toolkit": "🧰",
    "Data Scientist": "👩‍💻", "Data Science Intern": "🌱",
    "Education": "🎓", "Certifications": "📜", "Publications": "📚", "Workshops": "🧑‍🏫", "Awards": "🏆", "Memberships": "🤝",
}
