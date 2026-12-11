def extract_skills(text):

    text_lower = text.lower()

    skills_list = [

        "python",
        "java",
        "c",
        "c++",
        "c#",

        "html",
        "css",
        "javascript",

        "flask",
        "django",

        "sql",
        "mysql",
        "postgresql",

        "mongodb",

        "react",
        "node.js",

        "git",
        "github",

        "docker",

        "aws",
        "azure",
        "google cloud",

        "machine learning",
        "deep learning",

        "artificial intelligence",
        "ai",

        "data science",
        "data analysis",

        "pandas",
        "numpy",

        "tensorflow",
        "pytorch",

        "nlp",

        "communication",
        "leadership",
        "problem solving"
    ]

    found_skills = []

    for skill in skills_list:

        if skill in text_lower:

            found_skills.append(skill)

    return found_skills