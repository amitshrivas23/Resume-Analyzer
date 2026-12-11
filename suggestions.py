def get_suggestions(
    text,
    skills,
    missing_skills
):

    text_lower = text.lower()

    suggestions = []

    # Skills suggestion
    if len(skills) < 5:

        suggestions.append(
            "Add more relevant technical skills to your resume."
        )

    # Education
    if "education" not in text_lower:

        suggestions.append(
            "Add a clear Education section."
        )

    # Projects
    if "project" not in text_lower:

        suggestions.append(
            "Add academic or personal projects."
        )

    # Experience
    if (
        "experience" not in text_lower
        and "internship" not in text_lower
    ):

        suggestions.append(
            "Add internship, training or work experience if available."
        )

    # Certifications
    if (
        "certification" not in text_lower
        and "certificate" not in text_lower
    ):

        suggestions.append(
            "Add relevant certifications."
        )

    # Job skills
    if missing_skills:

        suggestions.append(
            "Consider learning these job-required skills: "
            + ", ".join(missing_skills)
        )

    # Contact information
    if "@" not in text:

        suggestions.append(
            "Make sure your email address is included."
        )

    # Final message
    if not suggestions:

        suggestions.append(
            "Your resume contains the main sections and skills detected by the analyzer."
        )

    return suggestions