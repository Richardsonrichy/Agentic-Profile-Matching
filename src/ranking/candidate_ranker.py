# =========================================================
# FILE:
# src/ranking/candidate_ranker.py
# =========================================================

import re

from src.utils.constants import *


class CandidateRanker:

    def __init__(self):
        pass

    # =====================================================
    # EXPERIENCE EXTRACTION
    # =====================================================

    def extract_experience(
        self,
        text
    ):

        match = re.search(

            r"(\d+)\s*years",

            text.lower()
        )

        if match:

            return int(
                match.group(1)
            )

        return 0

    # =====================================================
    # MATCH %
    # =====================================================

    def calculate_match_percentage(

        self,

        score,

        max_score
    ):

        if max_score == 0:

            return 0

        return round(

            (score / max_score) * 100
        )

    # =====================================================
    # RECOMMENDATION
    # =====================================================

    def generate_recommendation(

        self,

        percentage
    ):

        if percentage >= EXCELLENT_MATCH:

            return "Excellent Match"

        elif percentage >= 70:

            return "Strong Match"

        elif percentage >= 50:

            return "Moderate Match"

        return "Weak Match"

    # =====================================================
    # MAIN RANKING ENGINE
    # =====================================================

    def rank_candidates(

        self,

        results,

        requirements
    ):

        candidates = {}

        required_skills = requirements[
            "skills"
        ]

        priority_skills = requirements.get(

            "priority_skills",

            []
        )

        required_experience = requirements[
            "experience"
        ]

        max_score = 150

        for result in results:

            file_name = result.metadata[
                "file_name"
            ]

            content = result.page_content

            full_content = result.metadata.get(

                "full_content",

                content
            )

            # ==========================================
            # UNIQUE CANDIDATE
            # ==========================================

            if file_name not in candidates:

                candidates[file_name] = {

                    "file_name": file_name,

                    # semantic chunk
                    "content": content,

                    # FULL resume
                    "full_content":
                    full_content,

                    "score": 0,

                    "matched_skills": [],

                    "missing_skills": [],

                    "experience": (
                        self.extract_experience(
                            full_content
                        )
                    )
                }

            candidate = candidates[
                file_name
            ]

            # ==========================================
            # SKILL MATCHING
            # ==========================================

            for skill in required_skills:

                if (

                    skill.lower()
                    in full_content.lower()

                    and skill not in candidate[
                        "matched_skills"
                    ]
                ):

                    # PRIORITY SKILL

                    if skill in priority_skills:

                        candidate[
                            "score"
                        ] += 40

                    else:

                        candidate[
                            "score"
                        ] += 20

                    candidate[
                        "matched_skills"
                    ].append(skill)

            # ==========================================
            # EXPERIENCE SCORING
            # ==========================================

            experience = candidate[
                "experience"
            ]

            if experience >= required_experience:

                if experience >= 10:

                    candidate[
                        "score"
                    ] += 50

                elif experience >= 7:

                    candidate[
                        "score"
                    ] += 40

                else:

                    candidate[
                        "score"
                    ] += 30

            # ==========================================
            # MISSING SKILLS
            # ==========================================

            candidate[
                "missing_skills"
            ] = [

                skill

                for skill in required_skills

                if skill not in candidate[
                    "matched_skills"
                ]
            ]

            # ==========================================
            # PRIORITY PENALTY
            # ==========================================

            for skill in priority_skills:

                if skill not in candidate[
                    "matched_skills"
                ]:

                    candidate[
                        "score"
                    ] -= 20

        # ==============================================
        # FINAL PROCESSING
        # ==============================================

        for candidate in candidates.values():

            if candidate["score"] < 0:

                candidate["score"] = 0

            candidate[
                "match_percentage"
            ] = self.calculate_match_percentage(

                candidate["score"],

                max_score
            )

            candidate[
                "recommendation"
            ] = self.generate_recommendation(

                candidate[
                    "match_percentage"
                ]
            )

        ranked_candidates = sorted(

            candidates.values(),

            key=lambda x: x["score"],

            reverse=True
        )

        return ranked_candidates