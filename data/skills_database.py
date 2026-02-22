# Master skills database — used for matching resume vs job description

TECHNICAL_SKILLS = {
    "programming_languages": [
        "python", "java", "javascript", "typescript", "c++", "c#", "c",
        "ruby", "go", "rust", "kotlin", "swift", "scala", "r", "matlab",
        "php", "perl", "bash", "shell", "powershell", "dart", "lua"
    ],
    "web_frameworks": [
        "react", "angular", "vue", "next.js", "nuxt", "svelte",
        "django", "flask", "fastapi", "express", "node.js", "spring",
        "rails", "laravel", "asp.net", "fastify", "nestjs"
    ],
    "databases": [
        "sql", "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
        "sqlite", "oracle", "cassandra", "dynamodb", "firebase",
        "neo4j", "mariadb", "supabase", "pinecone"
    ],
    "cloud_devops": [
        "aws", "azure", "gcp", "docker", "kubernetes", "terraform",
        "jenkins", "ci/cd", "github actions", "gitlab ci", "ansible",
        "helm", "prometheus", "grafana", "nginx", "linux", "unix"
    ],
    "ml_ai": [
        "machine learning", "deep learning", "nlp", "computer vision",
        "tensorflow", "pytorch", "keras", "scikit-learn", "pandas",
        "numpy", "opencv", "hugging face", "langchain", "llm",
        "transformers", "bert", "gpt", "xgboost", "lightgbm",
        "neural network", "random forest", "regression", "classification"
    ],
    "tools_other": [
        "git", "github", "gitlab", "jira", "confluence", "slack",
        "figma", "postman", "vs code", "jupyter", "tableau", "power bi",
        "excel", "rest api", "graphql", "grpc", "microservices",
        "agile", "scrum", "kanban", "linux", "vim"
    ]
}

SOFT_SKILLS = [
    "communication", "teamwork", "leadership", "problem solving",
    "critical thinking", "time management", "adaptability", "creativity",
    "collaboration", "project management", "mentoring", "presentation",
    "analytical", "detail oriented", "self motivated", "fast learner"
]

# Flatten all technical skills into one list for quick lookup
ALL_TECHNICAL_SKILLS = []
for category, skills in TECHNICAL_SKILLS.items():
    ALL_TECHNICAL_SKILLS.extend(skills)

ALL_SKILLS = ALL_TECHNICAL_SKILLS + SOFT_SKILLS
