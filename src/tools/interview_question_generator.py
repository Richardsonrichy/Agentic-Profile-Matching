class InterviewQuestionGenerator:

    def __init__(self):

        self.question_bank = {

            "React": [
                "Explain React hooks.",
                "What is virtual DOM in React?",
                "How does state management work in React?"
            ],

            "AWS": [
                "How would you optimize AWS costs?",
                "Explain EC2 vs Lambda.",
                "How do you secure AWS resources?"
            ],

            "Kubernetes": [
                "Explain Kubernetes pod lifecycle.",
                "How does Kubernetes scaling work?",
                "What is the difference between Deployment and StatefulSet?"
            ],

            "Python": [
                "Explain Python decorators.",
                "What are Python generators?",
                "How does memory management work in Python?"
            ],

            "Docker": [
                "What is the difference between Docker and virtual machines?",
                "Explain Docker container lifecycle.",
                "How do you optimize Docker images?"
            ],

            "DevOps": [
                "Explain CI/CD pipelines.",
                "How do you handle production deployment failures?",
                "What are blue-green deployments?"
            ],

            "Terraform": [
                "What is Infrastructure as Code?",
                "How does Terraform state work?",
                "How do you manage Terraform modules?"
            ],

            "SQL": [
                "Explain SQL joins.",
                "What is database indexing?",
                "How would you optimize slow SQL queries?"
            ]
        }

    def generate_questions(
        self,
        candidate
    ):

        """
        Generate interview questions
        based on matched skills
        """

        questions = []

        matched_skills = candidate["matched_skills"]

        for skill in matched_skills:

            if skill in self.question_bank:

                questions.extend(
                    self.question_bank[skill]
                )

        # Default fallback questions

        if not questions:

            questions = [
                "Tell me about your previous projects.",
                "Describe a technical challenge you solved.",
                "Explain your most recent work experience."
            ]

        return questions