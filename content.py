"""All the text on the portfolio. Edit here, then run:  python build.py"""

NAME = "Priyanshi"
ROLE = "Data scientist and AI engineer"
INTRO = (
    "I build LLM and NLP pipelines that turn interviews, surveys and social posts "
    "into insights people can act on. My work runs from the first raw file to the final "
    "report, with checks at every stage so the results can be trusted."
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
# flow: (step, what happens in it)
# demo: (kind, caption, rows), a made-up example of the output. Kinds: talk, bars, table, route
def project(title, art, summary, about, did, flow, stack, demo):
    return dict(title=title, art=art, summary=summary, about=about, did=did, flow=flow, stack=stack, demo=demo)


PROJECTS = [
    project("Interview analysis", "voice", "Turning recorded conversations into research insights",
       ["Research interviews take hours to transcribe, translate and summarise. This work uses AI to shorten the path from a recording to a clear report.",
        "Conversations are messy: people interrupt each other, switch languages and answer a question ten minutes after it was asked. The pipeline keeps track of who said what, so each insight can be linked to the people behind it."],
       ["Worked with speech-to-text, speaker separation and translation", "Applied NLP to find sentiment, emotions, topics and themes", "Used language models to draft structured insights and presentations"],
       [("Recording", "Audio or video is uploaded"), ("Transcript", "Speech becomes text, split by speaker"), ("Translation", "Other languages are brought into one"), ("Themes and sentiment", "Answers are grouped and scored"), ("Report", "Insights are placed in an editable deck")],
       ["Python", "LLMs", "Speech-to-text", "NLP"],
       ("talk", "A tagged transcript", [("Interviewer", "What made you switch brands?", ""), ("Participant", "The old one was fine, but the refill pack is so much easier.", "Theme: convenience. Sentiment: positive")])),
    project("Social listening", "web", "Understanding what people say online",
       ["Public posts and comments hold useful opinions, but they are scattered and noisy. This work collects them, keeps what is relevant and shows the main themes.",
        "Keyword search alone brings back a lot of unrelated posts. Comparing the meaning of each post with the research question removes most of that noise before any deeper analysis begins."],
       ["Engineered web data collection pipelines", "Filtered content by relevance using text embeddings", "Applied sentiment analysis, topic categorisation and multilingual translation"],
       [("Research question", "The objective is turned into search terms"), ("Collect public posts", "Posts, comments and reviews are gathered"), ("Filter for relevance", "Unrelated content is removed by meaning"), ("Translate", "Posts are brought into one language"), ("Find themes", "Topics and sentiment are summarised")],
       ["Python", "Web scraping", "NLP", "LLMs", "Streamlit"],
       ("bars", "Share of posts by theme", [("Price", 38), ("Quality", 27), ("Delivery", 21), ("Packaging", 14)])),
    project("Synthetic data generation", "people", "Realistic data that follows the rules",
       ["Synthetic data is only useful when it is consistent. This work combines language models with rule-based checks to produce coherent, valid records.",
        "Each synthetic person starts with a profile, and every answer has to fit that profile as well as the logic of the questionnaire. When two answers contradict each other, the system finds the conflict, corrects it and checks the related answers again."],
       ["Designed pipelines that generate high-quality synthetic data", "Combined LLM output with logic checks and correction", "Improved speed with asynchronous processing"],
       [("Define structure", "Questions, quotas and rules are loaded"), ("Generate", "Profiles are built and answers written"), ("Check rules", "Every answer is tested against the logic"), ("Correct", "Conflicts are fixed with the reason attached"), ("Validate", "Related answers are checked again")],
       ["Python", "LLMs", "Asyncio", "Pydantic"],
       ("table", "One record after correction", [("Question", "First answer", "Final answer"), ("Owns a car", "No", "No"), ("Car brand", "Brand A", "*Skipped"), ("Main transport", "Metro", "Metro")])),
    project("Survey data pipelines", "table", "From raw responses to analysis-ready tables",
       ["Survey data arrives in many formats and needs careful preparation. This work automates cleaning, structuring and tabulation.",
        "Questions range from a simple yes or no to grids with several dimensions, and each type needs its own treatment. Because the stages are driven by configuration, a new survey can be processed without rewriting the pipeline."],
       ["Developed automated ETL and data validation workflows", "Worked on cross-tabulation and statistical testing", "Used topic modelling to organise open-ended answers"],
       [("Ingest", "Responses are read from different formats"), ("Validate and clean", "Low-quality answers are flagged"), ("Structure", "Each question type gets a clear schema"), ("Tabulate", "Weighted tables are tested for significance"), ("Report", "Tables become charts and slides")],
       ["Python", "Pandas", "PostgreSQL", "Airflow"],
       ("table", "A cross-tab with a significant difference marked", [("Would buy again", "18 to 34", "35 and over"), ("Yes", "*64%", "51%"), ("Not sure", "22%", "27%"), ("No", "14%", "22%")])),
    project("Conversational data assistant", "vectors", "Asking questions of data in plain language",
       ["Not everyone who needs an answer knows how a dataset is organised. This assistant lets people ask in their own words.",
        "The language model works out what is being asked and picks the right tool. The figures themselves come from a calculation on the real data, and people can keep refining the table with follow-up questions."],
       ["Connected an LLM to analysis tools through function calling", "Used semantic search to match questions to the right data", "Supported follow-up questions with conversation memory"],
       [("Question", "Someone asks in everyday words"), ("Understand intent", "The model chooses a suitable tool"), ("Find the right data", "Semantic search matches the variables"), ("Calculate", "A tabulation engine produces the numbers"), ("Answer", "The table is returned, ready for follow-ups")],
       ["Python", "LLMs", "Function calling", "Semantic search"],
       ("talk", "A short exchange", [("Researcher", "Show satisfaction by age group", ""), ("Assistant", "Here is the table. Satisfaction is highest among people aged 35 to 44.", "Tool used: build table"), ("Researcher", "Now only for women", "")])),
    project("Test data API", "graph", "Valid sample data for testing questionnaires",
       ["Questionnaires with branching logic are hard to test by hand. This service produces sample responses that follow valid routes.",
        "The questionnaire is treated as a graph, where each question is a point and each condition is a path between them. Walking those paths produces test data that behaves like real responses, so problems can be found before launch."],
       ["Worked on graph-based logic and condition checks", "Added exports for common analysis tools", "Integrated the generator into an API"],
       [("Read structure", "Questions and conditions are parsed"), ("Build graph", "Questions become connected points"), ("Find valid routes", "Possible paths are searched"), ("Generate", "Answers are created along each route"), ("Export", "Files are prepared for analysis tools")],
       ["Python", "FastAPI", "Graph logic", "Pandas"],
       ("route", "One valid route through a questionnaire", [("Q1", "Yes"), ("Q2", "Weekly"), ("Q3", "-"), ("Q4", "Online"), ("End", "Complete")])),
]

ABOUT = [
    "I lead work on the systems between raw research data and the decision someone makes with it. That covers collecting and cleaning the data, applying language models where they help, and building the pipelines and APIs that make it dependable.",
    "I have a degree in artificial intelligence and data science, and work at BioBrain Insights in Gurugram, where I received the Outstanding Contribution Award for consistent performance, ownership and impact.",
    "I like problems where language, statistics and engineering meet. A model’s answer is only a starting point for me: I want to know where it came from, how it was checked and whether someone else could repeat it.",
    "Outside my main projects I keep learning through certifications, workshops and research. I have published on cross-linguistic transfer learning and earned certifications from Oracle, Microsoft and Google.",
]

# (when, what, detail)
JOURNEY = [
    ("Nov 2021", "Started my degree", "B.Tech in artificial intelligence and data science"),
    ("Jul 2023", "First data science role", "Internship at Learn and Build, Jaipur"),
    ("Dec 2024", "Published and certified", "A paper on transfer learning, and Microsoft’s DP-600"),
    ("Feb 2025", "Joined BioBrain Insights", "Data Scientist, building AI for market research"),
    ("Now", "Leading the workflow", "From raw research data to finished insight"),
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

# Which projects use each skill area, as positions in PROJECTS (0 is the first)
PROJECT_SHORT = ["Interviews", "Social", "Synthetic", "Surveys", "Assistant", "Test data"]
USED_IN = {
    "LLM engineering": [0, 1, 2, 3, 4],
    "Agents and conversational AI": [2, 4],
    "NLP and text analytics": [0, 1, 3],
    "Embeddings and semantic search": [0, 1, 3, 4],
    "Speech, vision and media": [0],
    "Statistics and survey analysis": [2, 3, 4],
    "Synthetic data and rule engines": [2, 5],
    "Data engineering": [0, 2, 3],
    "Data collection": [1],
    "Backend, concurrency and testing": [0, 1, 2, 5],
    "Cloud, delivery and reporting": [0, 2, 3, 5],
}

# (stage, icon drawn in build.py, what happens, examples)
WORKFLOW = [
    ("Collect", "collect", "Bring interviews, surveys, social posts and campaign data into one place.", ["Recordings", "Survey files", "Public posts", "Ad exposure"]),
    ("Check", "check", "Clean the data, test it against rules and flag anything that looks wrong.", ["Validation", "Logic rules", "Quality flags"]),
    ("Analyse", "analyse", "Apply language models and statistics to find themes, differences and answers.", ["Themes", "Sentiment", "Significance tests"]),
    ("Deliver", "deliver", "Hand over results in the format each team already works with.", ["Presentations", "Tables", "APIs", "Chat"]),
]

EXPERIENCE = [
    {
        "title": "Data Scientist",
        "place": "BioBrain Insights (Tooliqa Innovations LLP), Gurugram",
        "dates": "Feb 2025 to present",
        "about": "I lead the end-to-end AI and data workflow for market research: how raw interviews, surveys and social posts are collected, checked, analysed and delivered as findings a client can use.",
        "points": [
            ("Workflow leadership", "Lead the workflow across seven connected codebases, working with engineering and analytics teams to turn research needs into production-ready solutions."),
            ("Interview analysis", "Recordings are routed to a speech-to-text service that suits the language, then translated and analysed. The output is question, section and executive insights in an editable presentation."),
            ("Social listening", "One research objective drives the whole run: search keywords, collection from social and retail platforms, relevance filtering, translation, sentiment and themes."),
            ("Synthetic data", "Personas and quotas guide LLM-generated answers. Validation flags contradictions, and a correction engine fixes them and rechecks every question the change affects."),
            ("Survey processing", "Configurable stages take responses through ingestion, cleaning, schema generation, open-text coding, weighted tables, significance testing, charts and slides."),
            ("Campaign measurement", "Ad exposure data is joined to survey responses, and exposed and control groups are compared to show whether a campaign moved brand measures."),
            ("Conversational analytics", "Assistants let researchers ask for a table in plain language, or question their own documents and get a streamed answer."),
            ("Deployment and scale", "Pipelines handle more than a million records, with scheduled runs, FastAPI services, Docker and cloud deployment on AWS and Azure."),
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

# (step, what I do, how it shows up in the work)
APPROACH = [
    ("Start with the decision", "I begin with the question the research has to answer, then work backwards to the data, the analysis and the format people need.",
     "In social listening, the research objective sets the search terms and decides which posts are relevant."),
    ("Break the work into stages", "Each stage has one job and a clear input and output, so it can be tested, rerun or replaced without disturbing the rest.",
     "Synthetic data grouping, validation and correction can run together or one at a time."),
    ("Use AI where judgement is needed", "Language models handle meaning, such as themes, summaries and intent. Fixed rules and statistics handle anything that must be exact.",
     "The data assistant uses an LLM to understand a request, while a tabulation engine calculates the numbers."),
    ("Check every output", "Model responses must fit a defined structure and pass logic checks. When one fails, the reason goes back to the model so it can correct the answer.",
     "Changing one survey answer triggers a new check of every question that depends on it."),
    ("Design for scale and failure", "I plan for slow services, rate limits and large files with concurrency, batching and retries, and record the status of each run.",
     "Scheduled jobs log each stage, so a failure can be traced to the step that caused it."),
    ("Deliver something people can use", "The work is finished when a researcher can act on it, in a format they already know, and their feedback shapes the next version.",
     "Results arrive as editable presentations, spreadsheets, SPSS files or a chat."),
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

CONTACT_TOPICS = [
    ("LLM and NLP pipelines", "Getting reliable, structured results from language models"),
    ("Research and survey data", "Interviews, open text, social posts and tabulation"),
    ("Synthetic data and agents", "Rule checking, personas and tools that answer questions"),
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
