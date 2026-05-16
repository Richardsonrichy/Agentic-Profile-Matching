# =========================================================
# FILE:
# src/tools/requirement_extractor.py
# =========================================================

import re


KNOWN_SKILLS = [

    "Python",
    "Java",
    "React",
    "Angular",
    "AWS",
    "Azure",
    "Docker",
    "Kubernetes",
    "Terraform",
    "SQL",
    "MongoDB",
    "Machine Learning",
    "AI",
    "LangChain",
    "Linux",
    "PowerShell",
    "JavaScript",
    "Node.js"
]


def extract_requirements(query):

    """
    Extract recruiter requirements
    """

    extracted_skills = []

    priority_skills = []

    # ======================================
    # EXPERIENCE EXTRACTION
    # ======================================

    experience_match = re.search(

        r"(\d+)\+?\s*years",

        query.lower()
    )

    experience = 0

    if experience_match:

        experience = int(
            experience_match.group(1)
        )

    # ======================================
    # SKILL EXTRACTION
    # ======================================

    for skill in KNOWN_SKILLS:

        if skill.lower() in query.lower():

            extracted_skills.append(skill)

    return {

        "skills": extracted_skills,

        "priority_skills": priority_skills,

        "experience": experience
    }