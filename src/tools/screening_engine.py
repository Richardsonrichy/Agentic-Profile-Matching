class ScreeningEngine:

    def initial_screening(
        self,
        ranked_candidates,
        top_n=3
    ):

        """
        Initial shortlist
        """

        return ranked_candidates[:top_n]

    def generate_improvement_suggestions(
        self,
        candidate
    ):

        """
        Generate suggestions
        for borderline candidates
        """

        suggestions = []

        # Missing Skills Suggestions

        for skill in candidate[
            "missing_skills"
        ]:

            suggestions.append(
                f"Improve {skill} knowledge"
            )

        # Experience Suggestion

        if candidate[
            "experience"
        ] < 5:

            suggestions.append(
                "Gain more industry experience"
            )

        # Weak Match Suggestion

        if candidate[
            "recommendation"
        ] == "Weak Match":

            suggestions.append(
                "Build more real-world projects"
            )

        return suggestions

    def deep_analysis(
        self,
        candidates
    ):

        """
        Deep analysis
        of shortlisted candidates
        """

        analysis_results = []

        for candidate in candidates:

            strengths = []

            gaps = []

            # Strengths

            if candidate[
                "matched_skills"
            ]:

                strengths.append(
                    "Matched required technical skills"
                )

            if candidate[
                "experience"
            ] >= 5:

                strengths.append(
                    "Strong industry experience"
                )

            # Gaps

            if candidate[
                "missing_skills"
            ]:

                gaps.append(
                    "Missing some required skills"
                )

            if candidate[
                "experience"
            ] < 5:

                gaps.append(
                    "Experience below preferred level"
                )

            # Suggestions

            suggestions = (
                self.generate_improvement_suggestions(
                    candidate
                )
            )

            analysis_results.append({

                "candidate": candidate[
                    "file_name"
                ],

                "recommendation": candidate[
                    "recommendation"
                ],

                "strengths": strengths,

                "gaps": gaps,

                "suggestions": suggestions
            })

        return analysis_results