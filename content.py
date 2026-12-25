"""All the text on the portfolio. Edit here, then run:  python build.py"""

NAME = "Priyanshi"
ROLE = "Data scientist and AI engineer"
INTRO = (
    "I build LLM applications, AI agents, NLP pipelines and the data engineering behind them. "
    "My work runs from raw data to a deployed service, with checks at every stage so the "
    "results can be trusted."
)

# Labels on the hero artwork: what goes in, what comes out
INPUTS = ["Audio", "Text", "Tables"]
OUTPUTS = ["Insights", "APIs", "Reports"]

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
    project("Speech AI and summarisation", "voice", "Turning recorded conversations into structured insight",
       ["Recorded conversations take hours to transcribe, translate and summarise. This work uses AI to shorten the path from a recording to a clear report.",
        "Conversations are messy: people interrupt each other, switch languages and answer a question ten minutes after it was asked. The pipeline keeps track of who said what, so each insight can be linked to the people behind it."],
       ["Integrated several speech-to-text services, with speaker separation and translation", "Applied NLP to find sentiment, emotions, topics and themes", "Used language models with structured outputs to draft summaries and presentations"],
       [("Recording", "Audio or video is uploaded"), ("Transcript", "Speech becomes text, split by speaker"), ("Translation", "Other languages are brought into one"), ("Themes and sentiment", "Statements are grouped and scored"), ("Report", "Insights are placed in an editable deck")],
       ["Python", "LLMs", "Speech-to-text", "NLP", "AWS"],
       ("talk", "A tagged transcript", [("Speaker 1", "What made you change provider?", ""), ("Speaker 2", "The old one was fine, but the new app is so much easier.", "Theme: ease of use. Sentiment: positive")])),
    project("NLP and text intelligence", "web", "Finding the signal in large volumes of public text",
       ["Public posts, comments and reviews hold useful opinions, but they are scattered and noisy. This work collects them, keeps what is relevant and shows the main themes.",
        "Keyword search alone brings back a lot of unrelated posts. Comparing the meaning of each post with the objective removes most of that noise before any deeper analysis begins."],
       ["Engineered web data collection pipelines across several platforms", "Filtered content by relevance using text embeddings", "Applied sentiment analysis, entity recognition, topic modelling and translation"],
       [("Objective", "A goal is turned into search terms"), ("Collect", "Posts, comments and reviews are gathered"), ("Filter for relevance", "Unrelated content is removed by meaning"), ("Translate", "Text is brought into one language"), ("Find themes", "Topics and sentiment are summarised")],
       ["Python", "Web scraping", "Embeddings", "NLP", "LLMs", "Streamlit"],
       ("bars", "Share of posts by theme", [("Price", 38), ("Quality", 27), ("Delivery", 21), ("Packaging", 14)])),
    project("Synthetic data generation", "people", "Realistic data that follows the rules",
       ["Synthetic data helps when real data is limited, but it is only useful when it is consistent. This work combines language models with rule-based checks to produce coherent, valid records.",
        "Each synthetic person starts with a profile, and every value has to fit that profile as well as the business rules. When two values contradict each other, the system finds the conflict, corrects it and checks the related fields again."],
       ["Designed pipelines that generate high-quality synthetic data", "Combined LLM output with validation, confidence scores and automated correction", "Improved speed with asynchronous processing and batching"],
       [("Define structure", "Fields, targets and rules are loaded"), ("Generate", "Profiles are built and values written"), ("Check rules", "Every value is tested against the logic"), ("Correct", "Conflicts are fixed with the reason attached"), ("Validate", "Related fields are checked again")],
       ["Python", "LLMs", "Asyncio", "Pydantic"],
       ("table", "One record after correction", [("Field", "First value", "Final value"), ("Owns a car", "No", "No"), ("Car brand", "Brand A", "*Removed"), ("Main transport", "Metro", "Metro")])),
    project("ETL pipelines and statistical analysis", "table", "From raw files to analysis-ready results",
       ["Raw data arrives in many formats and needs careful preparation. This work automates ingestion, cleaning, structuring and statistical analysis.",
        "Because the stages are driven by configuration, a new dataset can be processed without rewriting the pipeline. The results are weighted and tested for significance, so real differences stand out from random variation."],
       ["Developed automated ETL and data validation workflows", "Worked on significance testing, weighting and comparison of control and exposed groups", "Used topic modelling and zero-shot classification to organise free text"],
       [("Ingest", "Files are read from different formats"), ("Validate and clean", "Outliers and poor-quality records are flagged"), ("Structure", "Each field gets a clear schema"), ("Analyse", "Results are tested for significance"), ("Report", "Tables become charts and slides")],
       ["Python", "Pandas", "DuckDB", "PostgreSQL", "Airflow"],
       ("table", "A group comparison with a significant result marked", [("Measure", "Control", "Exposed"), ("Aware of product", "41%", "*49%"), ("Would consider it", "27%", "29%"), ("Would recommend it", "18%", "18%")])),
    project("AI agent and RAG assistant", "vectors", "Asking questions of data and documents in plain language",
       ["Not everyone who needs an answer knows how a dataset is organised, or which document to open. These assistants let people ask in their own words.",
        "For data, a language model works out what is being asked and picks the right tool, while the figures come from a calculation on the real data. For documents, relevant passages are retrieved from a vector store and used to answer."],
       ["Connected an LLM to analysis tools through function calling", "Used semantic search and vector stores to find the right data or passage", "Supported streamed answers, follow-up questions and conversation memory"],
       [("Question", "Someone asks in everyday words"), ("Understand intent", "The model chooses a suitable tool"), ("Retrieve", "Semantic search finds the right source"), ("Compute", "A tool calculates or gathers the facts"), ("Answer", "The reply is returned, ready for follow-ups")],
       ["Python", "LLMs", "RAG", "Function calling", "Semantic search", "FastAPI"],
       ("talk", "A short exchange", [("User", "Show satisfaction by region", ""), ("Assistant", "Here is the table. Satisfaction is highest in the north.", "Tool used: build table"), ("User", "Now only for new customers", "")])),
    project("Graph algorithms and data API", "graph", "Valid test data for complex decision logic",
       ["Forms and workflows with branching logic are hard to test by hand. This service produces sample records that follow valid routes.",
        "The logic is treated as a graph, where each step is a point and each condition is a path between them. Walking those paths produces test data that behaves like the real thing, so problems can be found before launch."],
       ["Worked on graph traversal and condition checks", "Added exports for common analysis tools", "Integrated the generator into an API"],
       [("Read structure", "Steps and conditions are parsed"), ("Build graph", "Steps become connected points"), ("Find valid routes", "Possible paths are searched"), ("Generate", "Values are created along each route"), ("Export", "Files are prepared for analysis tools")],
       ["Python", "FastAPI", "NetworkX", "Pandas"],
       ("route", "One valid route through a branching form", [("Step 1", "Yes"), ("Step 2", "Weekly"), ("Step 3", "-"), ("Step 4", "Online"), ("End", "Complete")])),
]

# Personal work on GitHub: (title, icon drawn in build.py, type, description, tools, link)
ML_WORK = [
    ("Animal image classifier", "layers", "Project", "A convolutional neural network that sorts photos into 100 animal species, with a web app that shows the prediction and its confidence.",
     ["TensorFlow", "Keras", "CNN", "Streamlit"], "https://github.com/prisha1505/CritterClassifier"),
    ("Channel recommender", "similar", "Project", "Explores a dataset of YouTube channels, then recommends similar ones using cosine similarity.",
     ["Pandas", "Cosine similarity", "Plotly"], "https://github.com/prisha1505/Recommendation-System-using-ML"),
    ("Business dashboards", "dash", "Project", "Interactive dashboards covering finance, sales, supply chain and banking customers.",
     ["Power BI", "Tableau", "SQL"], "https://github.com/prisha1505/BI-DashPro"),
    ("Generative models", "gen", "Hands-on labs", "Autoencoders, variational autoencoders and GANs that learn to create new images, including faces.",
     ["GANs", "VAEs", "TensorFlow"], "https://github.com/prisha1505/CelebA-GAN-Experiments"),
    ("Vision and explainability", "focus", "Hands-on labs", "Object detection, U-Net segmentation and Grad-CAM, which shows the part of an image a model relied on.",
     ["U-Net", "Object detection", "Grad-CAM"], "https://github.com/prisha1505/GradCAM"),
    ("Distributed training", "gpus", "Hands-on labs", "Training models across several GPUs and on TPUs, with custom training loops.",
     ["Multi-GPU", "TPU", "Custom training"], "https://github.com/prisha1505/Multi-GPU-Mirrored-Strategy"),
]

ABOUT = [
    "I lead work on AI systems that connect raw data to the decision someone makes with it. That covers data engineering, language models, agents and statistics, along with the pipelines and APIs that make them dependable in production.",
    "I have a degree in artificial intelligence and data science, and work at BioBrain Insights in Gurugram, where I received the Outstanding Contribution Award for consistent performance, ownership and impact.",
    "I like problems where language, statistics and engineering meet. A model’s answer is only a starting point for me: I want to know where it came from, how it was checked and whether someone else could repeat it.",
    "Outside my main projects I keep learning through certifications, workshops and research, and by building machine learning and deep learning projects. I have published on cross-linguistic transfer learning and earned certifications from Oracle, Microsoft and Google.",
]

# (when, what, detail)
JOURNEY = [
    ("Nov 2021", "Started my degree", "B.Tech in artificial intelligence and data science"),
    ("Jul 2023", "First data science role", "Internship at Learn and Build, Jaipur"),
    ("Dec 2024", "Published and certified", "A paper on transfer learning, and Microsoft’s DP-600"),
    ("Feb 2025", "Joined BioBrain Insights", "Data Scientist, building LLM and data products"),
    ("Now", "Leading the workflow", "From raw data to deployed AI"),
]

# (area, how I use it, tools and techniques)
SKILLS = [
    ("Machine learning", "Framing a problem, preparing features, training a model and judging it on data it has not seen. I have used this in my internship, degree and personal projects.",
     ["Scikit-learn", "Regression", "Classification", "Recommenders", "Feature engineering", "Hyperparameter tuning", "Model evaluation", "Exploratory analysis"]),
    ("Deep learning and computer vision", "Building and training neural networks for images, from classifiers to generative models, and looking inside them to see what they learned.",
     ["TensorFlow", "Keras", "PyTorch", "CNNs", "Transfer learning", "GANs", "Autoencoders", "U-Net", "Object detection", "YOLOv8", "Grad-CAM", "Distributed training"]),
    ("Generative AI and LLMs", "Prompts that return validated, structured data instead of loose text, so the next step in a pipeline can rely on them. Long inputs are split by token count, and prompt caching and usage logs keep cost visible.",
     ["OpenAI API", "Gemini", "Claude", "DeepSeek", "LangChain", "Structured outputs", "JSON Schema", "Pydantic", "Function calling", "Prompt engineering", "Prompt caching", "Token budgeting"]),
    ("AI agents and RAG", "Assistants that choose the right tool for a request, retrieve the right passage, keep conversation memory, and work on real data rather than guessing.",
     ["RAG", "Vector stores", "Tool selection", "Conversation memory", "Streaming responses", "Claude Agent SDK", "JSON Patch", "Streamlit"]),
    ("Natural language processing", "Turning free text into topics, themes, sentiment and entities, with checks for gibberish, profanity and repeated answers.",
     ["Topic modelling", "Theme mapping", "Sentiment and emotion", "Named entity recognition", "Zero-shot classification", "KeyBERT", "spaCy", "NLTK", "Transformers", "Language detection"]),
    ("Embeddings and vector search", "Matching by meaning: filtering content against an objective, merging duplicate topics, and finding the data a person is asking about.",
     ["Sentence Transformers", "MPNet", "BGE", "Cosine similarity", "Similarity thresholds", "Semantic deduplication", "Fuzzy matching"]),
    ("Speech and multimodal AI", "Converting recordings into analysable data, with speakers separated, languages routed to a suitable service and facial emotions linked to timestamps.",
     ["AssemblyAI", "Sarvam AI", "Google Speech-to-Text", "Speechmatics", "Speaker diarization", "AWS Rekognition", "OpenCV", "MoviePy"]),
    ("Statistics and experimentation", "Testing whether a difference is real, comparing control and exposed groups, and weighting samples so results represent the right population.",
     ["Hypothesis testing", "Z-tests", "T-tests", "Control groups", "Outlier detection", "Weighted statistics", "Segmentation", "Sampling", "statsmodels", "SciPy"]),
    ("Data quality and synthetic data", "Generating data that obeys complex rules by combining LLM answers with deterministic logic, graph traversal and repeated validation.",
     ["Logic parsing", "Condition evaluation", "Directed graphs", "Depth-first search", "NetworkX", "Constraint checking", "Audit logging"]),
    ("Data engineering and ETL", "Modular, configuration-driven pipelines with scheduled runs, status tracking and fast processing of large files.",
     ["Airflow", "Pandas", "NumPy", "DuckDB", "Parquet", "PyArrow", "PostgreSQL", "SQLAlchemy", "Schema generation", "XML parsing"]),
    ("APIs and web data collection", "Gathering public data from social and retail platforms through APIs and scrapers, and handling rate limits, pagination and date ranges.",
     ["Apify", "Tavily", "Reddit API", "YouTube Data API", "Beautiful Soup", "aiohttp"]),
    ("Backend and API development", "APIs and workers that handle long jobs, with controlled concurrency, retries and caching around external services.",
     ["FastAPI", "Asyncio", "Semaphores", "Retry with backoff", "Redis", "Celery", "Ray", "JWT", "Playwright"]),
    ("MLOps and cloud deployment", "Deploying services through automated build pipelines, and delivering results as APIs, presentations and analysis files.",
     ["AWS", "Azure", "CI/CD", "Azure Blob Storage", "Azure DevOps", "Docker", "Git", "python-pptx", "OpenPyXL", "Matplotlib", "Word clouds"]),
    ("Languages and platforms", "Languages, frameworks and platforms from my studies, certifications and other work.",
     ["Python", "C++", "SQL", "FAISS", "LangGraph", "vLLM", "Ollama", "MLflow", "Spark", "Snowflake", "Tableau", "Power BI", "GCP", "Azure ML Studio"]),
]

# Which projects use each skill area, as positions in PROJECTS (0 is the first). 6 is the personal ML work.
PROJECT_SHORT = ["Speech AI", "NLP", "Synthetic data", "ETL", "AI agents", "Graph API", "Personal ML"]
USED_IN = {
    "Machine learning": [6],
    "Deep learning and computer vision": [6],
    "Generative AI and LLMs": [0, 1, 2, 3, 4],
    "AI agents and RAG": [2, 4],
    "Natural language processing": [0, 1, 3],
    "Embeddings and vector search": [0, 1, 3, 4],
    "Speech and multimodal AI": [0],
    "Statistics and experimentation": [2, 3, 4],
    "Data quality and synthetic data": [2, 5],
    "Data engineering and ETL": [0, 2, 3],
    "APIs and web data collection": [1],
    "Backend and API development": [0, 1, 2, 5],
    "MLOps and cloud deployment": [0, 2, 3, 4, 5],
}

# (stage, icon drawn in build.py, what happens, examples)
WORKFLOW = [
    ("Collect", "collect", "Bring audio, text, files and API data into one place.", ["Audio and video", "Files", "Web data", "APIs"]),
    ("Check", "check", "Clean the data, test it against rules and flag anything that looks wrong.", ["Validation", "Business rules", "Outliers"]),
    ("Model", "analyse", "Apply language models, NLP and statistics to find patterns and answers.", ["LLMs", "Embeddings", "Significance tests"]),
    ("Deliver", "deliver", "Ship results as a service or report that people can use straight away.", ["APIs", "Assistants", "Dashboards", "Reports"]),
]

EXPERIENCE = [
    {
        "title": "Data Scientist",
        "place": "BioBrain Insights (Tooliqa Innovations LLP), Gurugram",
        "dates": "Feb 2025 to present",
        "about": "I lead the end-to-end AI and data workflow: how raw audio, text and structured data are collected, checked, modelled and delivered as products people can use.",
        "points": [
            ("Technical leadership", "Lead the workflow across seven connected codebases, working with engineering and analytics teams to turn business requirements into production-ready solutions."),
            ("Generative AI and LLMs", "Build applications on OpenAI, Claude, Gemini and DeepSeek models, with prompts and typed schemas that return structured data, plus caching and token tracking to control cost."),
            ("AI agents and RAG", "Deliver assistants that call tools through function calling, search by meaning, retrieve passages from vector stores and stream answers with conversation memory."),
            ("Agentic workflows", "Design multi-step loops where a model generates, a validator checks and a correction step repairs, then rechecks everything the change affects before moving on."),
            ("Scalability and reliability", "Keep long AI jobs dependable with asynchronous calls, concurrency limits, batch processing and retries around external models and services."),
            ("Natural language processing", "Apply topic modelling, zero-shot classification, sentiment analysis, entity recognition and semantic deduplication to large volumes of multilingual text."),
            ("Model evaluation and guardrails", "Check model output with schemas, business rules and confidence thresholds. Failures are corrected automatically and recorded in an audit log."),
            ("Speech and multimodal AI", "Combine several speech-to-text services with speaker separation, translation and facial emotion analysis on AWS."),
            ("Statistics and experimentation", "Measure impact by comparing control and exposed groups, using weighting and significance tests to separate real effects from noise."),
            ("Data quality and synthetic data", "Generate realistic records with LLMs and rule engines, with targets that keep the overall mix accurate."),
            ("Data engineering and ETL", "Run configurable ETL pipelines on more than a million records with Airflow, PostgreSQL, DuckDB and Parquet, tracking the status of every stage."),
            ("MLOps and cloud deployment", "Ship FastAPI services with Docker and automated Azure DevOps pipelines, using AWS and Azure for hosting and storage."),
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

# (role, icon drawn in build.py, what I bring, evidence, key skills)
ROLES = [
    ("Machine learning engineer", "curve", "Train and evaluate models, then package them so other systems can use them.",
     ["Built classification and regression models in my internship and projects", "Trained a CNN on 100 image classes and served it in a web app", "Practised multi-GPU and TPU training"],
     ["TensorFlow", "Scikit-learn", "Docker", "FastAPI"]),
    ("AI engineer", "prompt", "Turn language models into dependable product features with predictable output.",
     ["Work with four LLM providers in production code", "Use typed schemas, caching and token tracking", "Build document search with vector stores and streamed answers"],
     ["LLMs", "RAG", "Embeddings", "Pydantic"]),
    ("Agentic AI engineer", "agent", "Design systems where a model plans, uses tools and checks its own work.",
     ["Connect models to tools with function calling", "Run generate, validate and correct loops", "Add conversation memory, confidence thresholds and audit logs"],
     ["Function calling", "Tool selection", "Memory", "Guardrails"]),
    ("Data scientist", "bell", "Find out what the data says, how certain it is and what to do next.",
     ["Compare control and exposed groups with significance tests", "Analyse text through topics, sentiment and embeddings", "Present results as tables, charts and clear reports"],
     ["Statistics", "NLP", "SQL", "Pandas"]),
]

# (step, what I do, how it shows up in the work)
APPROACH = [
    ("Start with the decision", "I begin with the problem to solve and how success will be measured, then work backwards to the data, the model and the format people need.",
     "In text analysis, the objective sets the search terms and decides which content is relevant."),
    ("Break the work into stages", "Each stage has one job and a clear input and output, so it can be tested, rerun or replaced without disturbing the rest.",
     "Synthetic data grouping, validation and correction can run together or one at a time."),
    ("Use AI where judgement is needed", "Language models handle meaning, such as themes, summaries and intent. Fixed rules and statistics handle anything that must be exact.",
     "The data assistant uses an LLM to understand a request, while a separate engine calculates the numbers."),
    ("Check every output", "Model responses must fit a defined structure and pass logic checks. When one fails, the reason goes back to the model so it can correct the answer.",
     "Changing one value triggers a new check of every field that depends on it."),
    ("Design for scale and failure", "I plan for slow services, rate limits and large files with concurrency, batching and retries, and record the status of each run.",
     "Scheduled jobs log each stage, so a failure can be traced to the step that caused it."),
    ("Deliver something people can use", "The work is finished when someone can act on it, in a format they already know, and their feedback shapes the next version.",
     "Results arrive as an API, a chat assistant, an editable presentation or a spreadsheet."),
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
    ("LLM applications, RAG and agents", "Getting reliable, structured results from language models"),
    ("Data science and machine learning", "NLP, statistics, experimentation and predictive models"),
    ("Data pipelines and APIs", "Taking AI from a notebook to a dependable service"),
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
    "Speech AI and summarisation": "🎙️", "NLP and text intelligence": "🌐", "Synthetic data generation": "🧬", "ETL pipelines and statistical analysis": "🧱", "AI agent and RAG assistant": "🤖", "Graph algorithms and data API": "🎲",
    "Machine learning": "📈", "Deep learning and computer vision": "🧠", "Generative AI and LLMs": "✨", "AI agents and RAG": "🤖", "Natural language processing": "📝",
    "Embeddings and vector search": "🔍", "Speech and multimodal AI": "🎬", "Statistics and experimentation": "📊",
    "Data quality and synthetic data": "🧪", "Data engineering and ETL": "🛠️", "APIs and web data collection": "🧲",
    "Backend and API development": "⚙️", "MLOps and cloud deployment": "☁️", "Languages and platforms": "🧰",
    "Data Scientist": "👩‍💻", "Data Science Intern": "🌱",
    "Education": "🎓", "Certifications": "📜", "Publications": "📚", "Workshops": "🧑‍🏫", "Awards": "🏆", "Memberships": "🤝",
}
