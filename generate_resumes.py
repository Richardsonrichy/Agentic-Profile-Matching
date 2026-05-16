import os
import random

from faker import Faker

from docx import Document

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


# ======================================================
# INITIALIZE FAKER
# ======================================================

fake = Faker()


# ======================================================
# SKILLS DATABASE
# ======================================================

SKILLS = {

    "Frontend Developer": [

        "React",
        "Angular",
        "JavaScript",
        "TypeScript",
        "HTML",
        "CSS",
        "Redux",
        "Next.js",
        "Node.js",
        "AWS"
    ],

    "Backend Developer": [

        "Python",
        "Java",
        "Node.js",
        "SQL",
        "MongoDB",
        "Docker",
        "Linux",
        "REST API",
        "Azure",
        "AWS"
    ],

    "Full Stack Developer": [

        "React",
        "Node.js",
        "Python",
        "JavaScript",
        "MongoDB",
        "SQL",
        "AWS",
        "Docker",
        "Kubernetes",
        "Terraform"
    ],

    "DevOps Engineer": [

        "Docker",
        "Kubernetes",
        "Terraform",
        "Linux",
        "AWS",
        "Azure",
        "CI/CD",
        "Jenkins",
        "PowerShell",
        "Python"
    ],

    "Cloud Engineer": [

        "AWS",
        "Azure",
        "Terraform",
        "Docker",
        "Kubernetes",
        "Linux",
        "Python",
        "Cloud Security",
        "DevOps",
        "Monitoring"
    ],

    "AI Engineer": [

        "Python",
        "Machine Learning",
        "AI",
        "LangChain",
        "TensorFlow",
        "PyTorch",
        "LLMs",
        "Vector Databases",
        "Docker",
        "AWS"
    ],

    "Data Scientist": [

        "Python",
        "Machine Learning",
        "Pandas",
        "NumPy",
        "SQL",
        "Data Visualization",
        "TensorFlow",
        "Statistics",
        "AI",
        "Deep Learning"
    ]
}


# ======================================================
# JOB TITLES
# ======================================================

JOB_TITLES = list(SKILLS.keys())


# ======================================================
# PROJECT TEMPLATES
# ======================================================

PROJECTS = [

    "Developed scalable enterprise applications",

    "Implemented CI/CD automation pipelines",

    "Built cloud-native microservices architecture",

    "Optimized Kubernetes cluster performance",

    "Integrated AI-powered recommendation systems",

    "Created real-time analytics dashboards",

    "Migrated legacy applications to cloud infrastructure",

    "Improved API performance and scalability",

    "Implemented infrastructure-as-code using Terraform",

    "Developed secure authentication systems"
]


# ======================================================
# CERTIFICATIONS
# ======================================================

CERTIFICATIONS = [

    "AWS Certified Solutions Architect",

    "Microsoft Azure Administrator",

    "Certified Kubernetes Administrator",

    "HashiCorp Terraform Associate",

    "Google Professional Cloud Architect",

    "Docker Certified Associate"
]


# ======================================================
# GENERATE PROFESSIONAL SUMMARY
# ======================================================

def generate_professional_summary(

    experience,
    job_title,
    selected_skills
):

    return f"""
Results-driven {job_title} with {experience}+ years
of experience designing, developing, and maintaining
enterprise-scale applications and cloud solutions.

Strong expertise in {', '.join(selected_skills[:5])}
with hands-on experience in agile development,
system architecture, DevOps automation,
and scalable distributed systems.

Proven ability to collaborate with cross-functional teams,
deliver high-quality software solutions,
and optimize performance across cloud platforms.
"""


# ======================================================
# GENERATE EXPERIENCE SECTION
# ======================================================

def generate_experience_section(

    experience,
    job_title
):

    companies = [

        "Microsoft",
        "Google",
        "Amazon",
        "Infosys",
        "TCS",
        "Accenture",
        "Cognizant",
        "Wipro",
        "Capgemini",
        "IBM"
    ]

    experience_text = ""

    current_year = 2026

    years_left = experience

    role_count = random.randint(1, 3)

    for role in range(role_count):

        if years_left <= 0:
            break

        years_in_role = min(
            random.randint(1, 4),
            years_left
        )

        company = random.choice(companies)

        start_year = (
            current_year - years_left
        )

        end_year = (
            start_year + years_in_role
        )

        project_list = random.sample(
            PROJECTS,
            3
        )

        experience_text += f"""

{job_title} | {company}
{start_year} - {end_year}

Responsibilities:
- {project_list[0]}
- {project_list[1]}
- {project_list[2]}
"""

        years_left -= years_in_role

    return experience_text


# ======================================================
# GENERATE RESUME CONTENT
# ======================================================

def generate_resume_text():

    name = fake.name()

    email = fake.email()

    phone = fake.phone_number()

    location = (
        fake.city() +
        ", " +
        fake.country()
    )

    job_title = random.choice(
        JOB_TITLES
    )

    experience = random.randint(
        1,
        15
    )

    available_skills = SKILLS[
        job_title
    ]

    selected_skills = random.sample(

        available_skills,

        random.randint(6, 10)
    )

    certifications = random.sample(

        CERTIFICATIONS,

        random.randint(1, 3)
    )

    professional_summary = (
        generate_professional_summary(

            experience,

            job_title,

            selected_skills
        )
    )

    experience_section = (
        generate_experience_section(

            experience,

            job_title
        )
    )

    resume_text = f"""
==================================================
{name.upper()}
==================================================

Email:
{email}

Phone:
{phone}

Location:
{location}

Job Title:
{job_title}

Total Experience:
{experience} years


==================================================
PROFESSIONAL SUMMARY
==================================================

{professional_summary}


==================================================
TECHNICAL SKILLS
==================================================

{', '.join(selected_skills)}


==================================================
PROFESSIONAL EXPERIENCE
==================================================

{experience_section}


==================================================
EDUCATION
==================================================

Bachelor of Technology in Computer Science

University:
{fake.company()} University

Graduation Year:
{random.randint(2010, 2022)}


==================================================
CERTIFICATIONS
==================================================

{chr(10).join(['- ' + cert for cert in certifications])}


==================================================
PROJECT HIGHLIGHTS
==================================================

- Designed highly scalable enterprise solutions
- Worked with cloud-native distributed systems
- Improved infrastructure automation efficiency
- Built secure and resilient production systems
- Collaborated with cross-functional engineering teams


==================================================
ADDITIONAL INFORMATION
==================================================

- Strong problem-solving and debugging skills
- Experience working in Agile/Scrum environments
- Excellent communication and stakeholder management
- Familiar with SDLC and DevOps best practices
"""

    return name, resume_text


# ======================================================
# CREATE TXT RESUME
# ======================================================

def create_txt_resume(

    file_path,
    content
):

    with open(

        file_path,

        "w",

        encoding="utf-8"

    ) as file:

        file.write(content)


# ======================================================
# CREATE DOCX RESUME
# ======================================================

def create_docx_resume(

    file_path,
    content
):

    doc = Document()

    for line in content.split("\n"):

        doc.add_paragraph(line)

    doc.save(file_path)


# ======================================================
# CREATE PDF RESUME
# ======================================================

def create_pdf_resume(

    file_path,
    content
):

    c = canvas.Canvas(

        file_path,

        pagesize=letter
    )

    width, height = letter

    y = height - 40

    for line in content.split("\n"):

        c.drawString(

            40,

            y,

            line[:120]
        )

        y -= 15

        if y < 40:

            c.showPage()

            y = height - 40

    c.save()


# ======================================================
# MAIN
# ======================================================

def main():

    output_folder = (
        "data/resumes"
    )

    os.makedirs(

        output_folder,

        exist_ok=True
    )

    total_resumes = 100

    print(
        f"\nGenerating "
        f"{total_resumes} professional resumes...\n"
    )

    for i in range(total_resumes):

        name, content = (
            generate_resume_text()
        )

        safe_name = (
            name
            .replace(" ", "_")
            .replace(".", "")
        )

        file_type = random.choice([

            "pdf",

            "docx",

            "txt"
        ])

        file_path = (
            f"{output_folder}/"
            f"{safe_name}_{i}.{file_type}"
        )

        if file_type == "pdf":

            create_pdf_resume(

                file_path,

                content
            )

        elif file_type == "docx":

            create_docx_resume(

                file_path,

                content
            )

        else:

            create_txt_resume(

                file_path,

                content
            )

        print(
            f"Generated: {file_path}"
        )

    print(
        "\n100 professional resumes generated successfully!"
    )


# ======================================================
# ENTRY POINT
# ======================================================

if __name__ == "__main__":

    main()