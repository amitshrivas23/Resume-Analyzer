def match_job(skills, job_description):

    if not job_description.strip():

        return [], [], 0

    job_text = job_description.lower()

    matched_skills = []

    missing_skills = []

    for skill in skills:

        if skill.lower() in job_text:

            matched_skills.append(skill)

    # Common skills to check in job description
    common_skills = [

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

    required_skills = []

    for skill in common_skills:

        if skill.lower() in job_text:

            required_skills.append(skill)

    for skill in required_skills:

        if skill not in matched_skills:

            missing_skills.append(skill)

    if len(required_skills) == 0:

        match_percentage = 0

    else:

        match_percentage = round(
            (
                len(matched_skills)
                /
                len(required_skills)
            ) * 100
        )

    return (
        matched_skills,
        missing_skills,
        match_percentage
    )