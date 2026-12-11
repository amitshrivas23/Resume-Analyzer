def calculate_score(text, skills):

    text_lower = text.lower()

    breakdown = {}

    # =========================
    # SKILLS - 30 MARKS
    # =========================

    skill_score = min(
        len(skills) * 3,
        30
    )

    breakdown["Skills"] = skill_score

    # =========================
    # EDUCATION - 20 MARKS
    # =========================

    education_words = [
        "education",
        "bachelor",
        "master",
        "b.sc",
        "bsc",
        "computer science",
        "degree"
    ]

    if any(
        word in text_lower
        for word in education_words
    ):
        breakdown["Education"] = 20
    else:
        breakdown["Education"] = 0

    # =========================
    # PROJECTS - 20 MARKS
    # =========================

    project_words = [
        "project",
        "projects"
    ]

    if any(
        word in text_lower
        for word in project_words
    ):
        breakdown["Projects"] = 20
    else:
        breakdown["Projects"] = 0

    # =========================
    # EXPERIENCE - 15 MARKS
    # =========================

    experience_words = [
        "experience",
        "internship",
        "intern",
        "work experience"
    ]

    if any(
        word in text_lower
        for word in experience_words
    ):
        breakdown["Experience"] = 15
    else:
        breakdown["Experience"] = 0

    # =========================
    # CERTIFICATIONS - 15 MARKS
    # =========================

    certification_words = [
        "certification",
        "certificate",
        "certified"
    ]

    if any(
        word in text_lower
        for word in certification_words
    ):
        breakdown["Certifications"] = 15
    else:
        breakdown["Certifications"] = 0

    # =========================
    # TOTAL
    # =========================

    total_score = sum(
        breakdown.values()
    )

    total_score = min(
        total_score,
        100
    )

    return total_score, breakdown