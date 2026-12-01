
import re

# =====================================================
# EXPANDED ENGINEERING SKILLS DATABASE
# =====================================================

SKILL_CATEGORIES = {

    "Programming Languages": [
        "python", "java", "c", "c++", "c#", "javascript",
        "typescript", "php", "ruby", "go", "rust", "kotlin",
        "swift", "r", "matlab", "scala", "perl", "bash",
        "powershell", "dart"
    ],

    "Computer Science and Software Development": [
        "data structures", "algorithms", "object oriented programming",
        "oops", "operating systems", "computer networks", "dbms",
        "database management system", "software engineering",
        "software development", "web development", "api development",
        "rest api", "microservices", "cloud computing",
        "cybersecurity", "ethical hacking", "computer architecture",
        "compiler design", "distributed systems", "linux",
        "windows", "debugging", "unit testing", "software testing"
    ],

    "Artificial Intelligence and Machine Learning": [
        "artificial intelligence", "machine learning", "deep learning",
        "natural language processing", "computer vision",
        "neural networks", "generative ai", "large language models",
        "reinforcement learning", "supervised learning",
        "unsupervised learning", "tensorflow", "pytorch",
        "scikit-learn", "opencv", "keras", "hugging face",
        "transformers", "prompt engineering", "model training",
        "model evaluation", "feature engineering", "data preprocessing"
    ],

    "Data Science and Analytics": [
        "data science", "data analysis", "data analytics",
        "data visualization", "data mining", "big data",
        "statistics", "probability", "pandas", "numpy",
        "matplotlib", "seaborn", "excel", "advanced excel",
        "power bi", "tableau", "sql", "mysql", "postgresql",
        "mongodb", "sqlite", "data cleaning", "etl",
        "business intelligence", "power query", "dax"
    ],

    "Web and Application Development": [
        "html", "css", "bootstrap", "tailwind css", "react",
        "angular", "vue.js", "node.js", "express.js",
        "flask", "django", "fastapi", "spring boot",
        "next.js", "jquery", "json", "xml",
        "responsive web design", "frontend development",
        "backend development", "full stack development",
        "android development", "ios development",
        "flutter", "react native"
    ],

    "Mechanical Engineering": [
        "autocad", "solidworks", "catia", "creo",
        "ansys", "fusion 360", "siemens nx", "solid edge",
        "computer aided design", "computer aided manufacturing",
        "cad", "cam", "cnc", "finite element analysis",
        "thermodynamics", "fluid mechanics", "heat transfer",
        "manufacturing processes", "machine design",
        "engineering drawing", "strength of materials",
        "mechanics of materials", "mechanical vibrations",
        "industrial engineering", "quality control",
        "geometric dimensioning and tolerancing",
        "3d modelling", "additive manufacturing",
        "automobile engineering", "internal combustion engines",
        "robotic manufacturing"
    ],

    "Electrical Engineering": [
        "electrical machines", "power systems",
        "power electronics", "electrical circuits",
        "circuit analysis", "control systems",
        "electrical engineering", "electrical wiring",
        "electrical design", "electrical maintenance",
        "power generation", "power transmission",
        "power distribution", "transformers",
        "electric motors", "induction motors",
        "synchronous machines", "switchgear",
        "protection systems", "plc", "scada",
        "etap", "pscad", "simulink", "electrical simulation",
        "renewable energy", "solar energy", "wind energy",
        "electric vehicles", "battery management systems"
    ],

    "Electronics and Communication Engineering": [
        "embedded systems", "microcontrollers", "microprocessors",
        "arduino", "raspberry pi", "esp32", "esp8266",
        "digital electronics", "analog electronics",
        "digital signal processing", "signal processing",
        "vlsi", "verilog", "vhdl", "fpga",
        "pcb design", "kicad", "proteus", "multisim",
        "communication systems", "wireless communication",
        "antenna design", "microwave engineering",
        "semiconductor devices", "integrated circuits",
        "electronic circuit design", "internet of things",
        "iot", "sensors", "actuators", "bluetooth",
        "zigbee", "uart", "spi", "i2c"
    ],

    "Civil Engineering": [
        "autocad civil 3d", "staad pro", "etabs",
        "revit", "primavera", "ms project",
        "structural analysis", "structural design",
        "concrete technology", "reinforced cement concrete",
        "rcc design", "steel structure design",
        "geotechnical engineering", "soil mechanics",
        "surveying", "transportation engineering",
        "highway engineering", "environmental engineering",
        "water resources engineering", "hydraulics",
        "building information modelling",
        "bim", "quantity surveying",
        "construction management", "estimation and costing",
        "building materials", "foundation engineering"
    ],

    "Robotics and Automation": [
        "robotics", "robotic engineering", "robot kinematics",
        "robot dynamics", "robot operating system",
        "ros", "ros 2", "slam", "path planning",
        "motion planning", "robot simulation", "gazebo",
        "moveit", "industrial automation",
        "process automation", "robotic process automation",
        "rpa", "autonomous systems", "autonomous navigation",
        "sensor fusion", "machine vision",
        "human robot interaction", "actuator control",
        "robot programming", "robotic arms"
    ],

    "Cloud, DevOps and Cybersecurity": [
        "aws", "amazon web services", "microsoft azure",
        "google cloud", "docker", "kubernetes",
        "jenkins", "git", "github", "gitlab",
        "ci/cd", "devops", "cloud security",
        "network security", "penetration testing",
        "vulnerability assessment", "cryptography",
        "firewalls", "ethical hacking", "owasp",
        "version control"
    ],

    "General Professional Skills": [
        "communication", "teamwork", "leadership",
        "problem solving", "critical thinking",
        "project management", "time management",
        "analytical thinking", "decision making",
        "adaptability", "collaboration", "agile",
        "scrum", "technical documentation",
        "presentation skills", "research",
        "management", "planning"
    ]
}

# Convert categorized database into the flat list
# expected by the existing project functions.

SKILLS_DATABASE = list(dict.fromkeys(
    skill
    for category in SKILL_CATEGORIES.values()
    for skill in category
))


# =====================================================
# SKILL ALIASES
# Different names mapped to one standard skill
# =====================================================

SKILL_ALIASES = {
    "ml": "machine learning",
    "ai": "artificial intelligence",
    "nlp": "natural language processing",
    "dl": "deep learning",
    "js": "javascript",
    "ts": "typescript",
    "oops": "object oriented programming",
    "dsa": "algorithms",
    "dbms": "dbms",
    "iot": "internet of things",
    "ros": "robot operating system",
    "golang": "go",
    "rpa": "robotic process automation",
    "bim": "building information modelling",
    "cad": "cad",
    "cam": "cam",
    "plc": "plc",
    "vlsi": "vlsi",
    "eda": "electronic circuit design",
    "rcc": "reinforced cement concrete",
    "fe analysis": "finite element analysis",
    "ansys workbench": "ansys",
    "powerbi": "power bi",
    "nodejs": "node.js",
    "reactjs": "react",
    "postgres": "postgresql",
    "tf": "tensorflow",
    "pytorch framework": "pytorch"
}


# =====================================================
# IMPROVED SKILL EXTRACTION
# =====================================================

def extract_skills(text):

    text = text.lower()
    found_skills = []

    # Search standard skill names
    for skill in SKILLS_DATABASE:

        # Special handling for short programming languages.
        if skill == "c":
            pattern = r"(?<![a-z0-9])c(?![a-z0-9+#])"

        elif skill == "go":
            # Avoid matching the ordinary English word "go".
            pattern = r"(?<![a-z0-9])(?:golang|go programming|go language)(?![a-z0-9])"

        elif skill == "r":
            # Avoid matching the ordinary letter "r".
            pattern = r"(?<![a-z0-9])r programming(?![a-z0-9])"

        else:
            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(skill)
                + r"(?![a-z0-9])"
            )

        if re.search(pattern, text):
            found_skills.append(skill)

    # Search aliases and convert them to standard names
    for alias, standard_skill in SKILL_ALIASES.items():

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(alias)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text):
            if standard_skill not in found_skills:
                found_skills.append(standard_skill)

    return found_skills


def analyze_skills(resume_skills, job_skills):

    matched = []
    missing = []

    for skill in job_skills:
        if skill in resume_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    if len(job_skills) > 0:
        score = (len(matched) / len(job_skills)) * 100
    else:
        score = 0

    return matched, missing, round(score, 2)




def recommend_skills(missing_skills):

    learning_guide = {
        "python": "Study Python basics, functions, loops and object-oriented programming. Practice by building a calculator or automation tool.",
        "java": "Learn Java syntax, OOP, collections and exception handling. Practice by building a student management system.",
        "sql": "Learn SELECT, JOIN, GROUP BY and database operations. Practice by creating a student database.",
        "html": "Learn HTML elements, forms and semantic structure. Practice by building a personal portfolio page.",
        "css": "Learn selectors, Flexbox, Grid and responsive design. Practice by styling a portfolio website.",
        "javascript": "Learn variables, functions, DOM manipulation and events. Practice by building an interactive to-do list.",
        "react": "Study components, props, state and hooks. Practice by creating a React task manager.",
        "flask": "Learn Flask routes, templates and form handling. Practice by building a simple web application.",
        "django": "Learn Django models, views, templates and URLs. Practice by creating a blog application.",
        "machine learning": "Study supervised learning, classification and model evaluation. Practice by building a simple prediction model.",
        "deep learning": "Learn neural networks, activation functions and model training. Practice by building an image classifier.",
        "artificial intelligence": "Study AI fundamentals, search algorithms and machine learning concepts. Practice by creating a simple chatbot.",
        "data science": "Learn data cleaning, statistics and data visualization. Practice by analysing a public dataset.",
        "data analysis": "Study data cleaning, Excel, Python and visualization. Practice by preparing a sales analysis report.",
        "excel": "Learn formulas, sorting, filtering and pivot tables. Practice by creating a sales dashboard.",
        "power bi": "Learn data modelling, Power Query and dashboards. Practice by building a business performance dashboard.",
        "tableau": "Learn charts, filters and interactive dashboards. Practice by visualizing a sales dataset.",
        "mongodb": "Study collections, documents and CRUD operations. Practice by building a small database application.",
        "mysql": "Learn relational databases, SQL queries and table relationships. Practice by designing a library database.",
        "git": "Learn commits, branches and version control. Practice by tracking a software project.",
        "github": "Learn repositories, pull requests and collaboration. Practice by publishing a project on GitHub.",
        "communication": "Improve verbal and written communication. Practice by presenting a project clearly.",
        "teamwork": "Develop collaboration and task-sharing skills. Practice through a group project.",
        "problem solving": "Practice logical thinking and coding challenges. Solve problems on beginner programming platforms.",
        "leadership": "Develop planning, decision-making and coordination skills. Practice by leading a small team project.",
        "project management": "Learn task planning, milestones and project tracking. Practice by managing a project using a task board."
    }

    recommendations = []

    for skill in missing_skills:
        if skill in learning_guide:
            recommendations.append(
                skill.title() + ": " + learning_guide[skill]
            )
        else:
            recommendations.append(
                "Learn " + skill + " through tutorials and practical projects."
            )

    return recommendations



from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_text_similarity(resume_text, job_text):

    documents = [resume_text, job_text]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    try:
        vectors = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )

        score = similarity[0][0] * 100

        return round(score, 2)

    except ValueError:
        return 0.0


def check_resume_sections(resume_text):

    section_keywords = {
        "Contact Information": [
            "contact", "contact information", "personal details"
        ],
        "Professional Summary": [
            "summary", "professional summary", "career objective",
            "objective", "profile"
        ],
        "Education": [
            "education", "educational qualifications", "academic qualifications"
        ],
        "Work Experience": [
            "experience", "work experience", "professional experience",
            "employment history"
        ],
        "Skills": [
            "skills", "technical skills", "core skills", "key skills"
        ],
        "Projects": [
            "projects", "academic projects", "personal projects"
        ],
        "Certifications": [
            "certifications", "certificates", "licenses and certifications"
        ]
    }

    # Convert the resume into individual, cleaned lines.
    lines = [
        line.strip().lower().strip(" :#-")
        for line in resume_text.splitlines()
        if line.strip()
    ]

    results = {}

    for section, keywords in section_keywords.items():
        found = False

        for line in lines:
            for keyword in keywords:
                if line == keyword or line.startswith(keyword + ":"):
                    found = True
                    break

            if found:
                break

        results[section] = found

    return results


def calculate_resume_quality(resume_text, resume_skills, resume_sections):

    score = 0
    suggestions = []

    # Check resume length
    word_count = len(resume_text.split())

    if word_count >= 100:
        score += 20
    else:
        suggestions.append(
            "Add more relevant information to your resume."
        )

    # Check important resume sections
    important_sections = [
        "Education",
        "Skills",
        "Projects",
        "Work Experience"
    ]

    for section in important_sections:

        if resume_sections.get(section, False):
            score += 15
        else:
            suggestions.append(
                "Consider adding a " + section + " section."
            )

    # Check recognized skills
    if len(resume_skills) >= 5:
        score += 20
    elif len(resume_skills) >= 3:
        score += 10
        suggestions.append(
            "Include more relevant skills where applicable."
        )
    else:
        suggestions.append(
            "Add relevant technical and professional skills."
        )

    score = min(score, 100)

    if not suggestions:
        suggestions.append(
            "Your resume contains the basic sections checked by this tool."
        )

    return score, suggestions
