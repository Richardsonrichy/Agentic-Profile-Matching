class CandidateComparer:

    def compare_candidates(
        self,
        ranked_candidates
    ):

        """
        Compare top candidates side-by-side
        """

        # Need at least 2 candidates
        if len(ranked_candidates) < 2:

            return "Not enough candidates to compare."

        comparisons = []

        # Highest ranked candidate
        top_candidate = ranked_candidates[0]

        # Compare against remaining candidates
        for candidate in ranked_candidates[1:]:

            comparison_text = f"""

==================================================
CANDIDATE COMPARISON
==================================================

TOP CANDIDATE
--------------------------------------------------

Candidate:
{top_candidate['file_name']}

Score:
{top_candidate['score']}

Match Percentage:
{top_candidate['match_percentage']}%

Experience:
{top_candidate['experience']} years

Matched Skills:
{", ".join(top_candidate['matched_skills'])}

Missing Skills:
{
", ".join(top_candidate['missing_skills'])
if top_candidate['missing_skills']
else "None"
}

Recommendation:
{top_candidate['recommendation']}


==================================================
COMPARED CANDIDATE
==================================================

Candidate:
{candidate['file_name']}

Score:
{candidate['score']}

Match Percentage:
{candidate['match_percentage']}%

Experience:
{candidate['experience']} years

Matched Skills:
{", ".join(candidate['matched_skills'])}

Missing Skills:
{
", ".join(candidate['missing_skills'])
if candidate['missing_skills']
else "None"
}

Recommendation:
{candidate['recommendation']}


==================================================
WHY TOP CANDIDATE RANKED HIGHER
==================================================

"""

            reasons = []

            # Higher score
            if (
                top_candidate["score"]
                > candidate["score"]
            ):

                reasons.append(
                    "✔ Higher overall score"
                )

            # Better experience
            if (
                top_candidate["experience"]
                > candidate["experience"]
            ):

                reasons.append(
                    "✔ More years of experience"
                )

            # Better skill coverage
            if (
                len(top_candidate["matched_skills"])
                > len(candidate["matched_skills"])
            ):

                reasons.append(
                    "✔ Matched more required skills"
                )

            # Fewer missing skills
            if (
                len(top_candidate["missing_skills"])
                < len(candidate["missing_skills"])
            ):

                reasons.append(
                    "✔ Fewer missing skills"
                )

            # If no major difference
            if not reasons:

                reasons.append(
                    "✔ Similar candidate profile"
                )

            comparison_text += "\n".join(reasons)

            comparisons.append(comparison_text)

        return comparisons