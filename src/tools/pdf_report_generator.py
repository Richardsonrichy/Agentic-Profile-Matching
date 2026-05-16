from reportlab.platypus import (

    SimpleDocTemplate,

    Paragraph,

    Spacer

)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib.pagesizes import letter


class PDFReportGenerator:

    def __init__(self):

        self.styles = (
            getSampleStyleSheet()
        )

    def generate_report(

        self,

        ranked_candidates,

        screening_results,

        interview_questions,

        output_path=
        "recruitment_report.pdf"
    ):

        doc = SimpleDocTemplate(

            output_path,

            pagesize=letter
        )

        elements = []

        title = Paragraph(

            "AI Recruitment Report",

            self.styles["Title"]
        )

        elements.append(title)

        elements.append(
            Spacer(1, 20)
        )

        # ======================================
        # CANDIDATES
        # ======================================

        heading = Paragraph(

            "Top Candidates",

            self.styles["Heading1"]
        )

        elements.append(heading)

        for candidate in ranked_candidates:

            text = f"""

            <b>Candidate:</b>
            {candidate['file_name']}<br/>

            <b>Match Percentage:</b>
            {candidate['match_percentage']}%<br/>

            <b>Recommendation:</b>
            {candidate['recommendation']}<br/>

            <b>Experience:</b>
            {candidate['experience']} years<br/>

            <b>Matched Skills:</b>
            {", ".join(candidate['matched_skills'])}
            <br/><br/>

            """

            paragraph = Paragraph(

                text,

                self.styles["BodyText"]
            )

            elements.append(paragraph)

            elements.append(
                Spacer(1, 12)
            )

        # ======================================
        # SCREENING RESULTS
        # ======================================

        heading = Paragraph(

            "Screening Results",

            self.styles["Heading1"]
        )

        elements.append(heading)

        for result in screening_results:

            text = f"""

            <b>Candidate:</b>
            {result['candidate']}<br/>

            <b>Recommendation:</b>
            {result['recommendation']}<br/>

            <b>Strengths:</b>
            {", ".join(result['strengths'])}
            <br/>

            <b>Gaps:</b>
            {", ".join(result['gaps']) if result['gaps'] else "None"}
            <br/><br/>

            """

            paragraph = Paragraph(

                text,

                self.styles["BodyText"]
            )

            elements.append(paragraph)

            elements.append(
                Spacer(1, 12)
            )

        # ======================================
        # INTERVIEW QUESTIONS
        # ======================================

        heading = Paragraph(

            "Interview Questions",

            self.styles["Heading1"]
        )

        elements.append(heading)

        for candidate, questions in (
            interview_questions.items()
        ):

            question_text = "<br/>".join(
                questions
            )

            text = f"""

            <b>Candidate:</b>
            {candidate}<br/>

            <b>Questions:</b><br/>
            {question_text}
            <br/><br/>

            """

            paragraph = Paragraph(

                text,

                self.styles["BodyText"]
            )

            elements.append(paragraph)

            elements.append(
                Spacer(1, 12)
            )

        doc.build(elements)

        return output_path