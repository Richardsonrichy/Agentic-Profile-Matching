import streamlit as st

from src.agents.matching_agent import agent

from src.tools.pdf_report_generator import (
    PDFReportGenerator
)


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(

    page_title="AI Recruitment Agent",

    page_icon="🤖",

    layout="wide"
)


# ==================================================
# PDF GENERATOR
# ==================================================

pdf_generator = PDFReportGenerator()


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.title(
        "AI Recruitment Agent"
    )

    st.markdown("---")

    st.markdown(
        """
        ### Features
        
        ✅ Semantic Resume Search
        
        ✅ LangGraph Workflow
        
        ✅ Multi-Round Screening
        
        ✅ Explainable AI
        
        ✅ Recruiter Feedback Loop
        
        ✅ Interview Questions
        
        ✅ PDF Report Export
        """
    )

    st.markdown("---")

    st.info(
        "Built using LangGraph + RAG + ChromaDB"
    )


# ==================================================
# MAIN HEADER
# ==================================================

st.title(
    "🤖 AI Recruitment Dashboard"
)

st.markdown(
    """
    Intelligent semantic resume matching
    powered by LangGraph + RAG
    """
)

st.divider()


# ==================================================
# INPUT SECTION
# ==================================================

col1, col2 = st.columns(2)

with col1:

    query = st.text_input(

        "Hiring Query",

        placeholder=
        "React developer 5 years"
    )

with col2:

    feedback = st.text_input(

        "Recruiter Feedback",

        placeholder=
        "Prioritize AWS"
    )


search_button = st.button(
    "Search Candidates"
)


# ==================================================
# RUN AGENT
# ==================================================

if search_button:

    if not query:

        st.warning(
            "Please enter a hiring query."
        )

    else:

        with st.spinner(

            "Processing candidates..."
        ):

            response = agent.invoke({

                "query": query,

                "feedback": feedback

            })

        st.success(
            "Candidates processed successfully!"
        )

        # ==========================================
        # RANKING EXPLANATIONS
        # ==========================================

        if response.get(
            "ranking_reason"
        ):

            with st.expander(
                "Ranking Adjustments Applied"
            ):

                for reason in response[
                    "ranking_reason"
                ]:

                    st.write(f"• {reason}")

        # ==========================================
        # PDF EXPORT
        # ==========================================

        pdf_path = (
            pdf_generator.generate_report(

                response[
                    "ranked_candidates"
                ],

                response[
                    "screening_results"
                ],

                response[
                    "interview_questions"
                ]
            )
        )

        with open(
            pdf_path,
            "rb"
        ) as pdf_file:

            st.download_button(

                label=
                "Download Recruiter Report PDF",

                data=pdf_file,

                file_name=
                "recruitment_report.pdf",

                mime="application/pdf"
            )

        st.divider()

        # ==========================================
        # KPI METRICS
        # ==========================================

        ranked_candidates = response[
            "ranked_candidates"
        ]

        total_candidates = len(
            ranked_candidates
        )

        strong_matches = len([

            candidate

            for candidate in ranked_candidates

            if candidate[
                "match_percentage"
            ] >= 70
        ])

        avg_match = 0

        if ranked_candidates:

            avg_match = round(

                sum([

                    candidate[
                        "match_percentage"
                    ]

                    for candidate in ranked_candidates

                ]) / len(ranked_candidates)

            )

        metric1, metric2, metric3 = (
            st.columns(3)
        )

        metric1.metric(

            "Total Candidates",

            total_candidates
        )

        metric2.metric(

            "Strong Matches",

            strong_matches
        )

        metric3.metric(

            "Average Match %",

            f"{avg_match}%"
        )

        st.divider()

        # ==========================================
        # TABS
        # ==========================================

        tab1, tab2, tab3 = st.tabs([

            "Top Candidates",

            "Screening Results",

            "Interview Questions"

        ])


        # ==========================================
        # TAB 1 — TOP CANDIDATES
        # ==========================================

        with tab1:

            st.header(
                "Top Candidates"
            )

            if not ranked_candidates:

                st.warning(
                    "No matching candidates found."
                )

            else:

                for candidate in ranked_candidates:

                    with st.expander(

                        f"{candidate['file_name']} "
                        f"({candidate['match_percentage']}%)"

                    ):

                        col1, col2, col3 = (
                            st.columns(3)
                        )

                        with col1:

                            st.metric(

                                "Match %",

                                f"{candidate['match_percentage']}%"
                            )

                        with col2:

                            st.metric(

                                "Experience",

                                f"{candidate['experience']} Years"
                            )

                        with col3:

                            st.metric(

                                "Recommendation",

                                candidate[
                                    "recommendation"
                                ]
                            )

                        st.write(
                            "### Matched Skills"
                        )

                        if candidate[
                            "matched_skills"
                        ]:

                            st.success(

                                ", ".join(

                                    candidate[
                                        "matched_skills"
                                    ]
                                )
                            )

                        else:

                            st.warning(
                                "No matched skills"
                            )

                        st.write(
                            "### Missing Skills"
                        )

                        if candidate[
                            "missing_skills"
                        ]:

                            st.error(

                                ", ".join(

                                    candidate[
                                        "missing_skills"
                                    ]
                                )
                            )

                        else:

                            st.success(
                                "No Missing Skills"
                            )

                        st.write(
    "### Resume Preview"
)

                        st.text_area(

                         "Full Resume",

                             candidate.get(

                           "full_content",

                           candidate["content"]
                            ),

                          height=500
                    )

        # ==========================================
        # TAB 2 — SCREENING RESULTS
        # ==========================================

        with tab2:

            st.header(
                "Screening Results"
            )

            screening_results = response[
                "screening_results"
            ]

            if not screening_results:

                st.warning(
                    "No screening results available."
                )

            else:

                for result in screening_results:

                    with st.expander(

                        result["candidate"]

                    ):

                        st.write(

                            f"### Recommendation: "
                            f"{result['recommendation']}"
                        )

                        # ======================
                        # STRENGTHS
                        # ======================

                        st.write(
                            "### Strengths"
                        )

                        if result[
                            "strengths"
                        ]:

                            for strength in result[
                                "strengths"
                            ]:

                                st.success(
                                    strength
                                )

                        else:

                            st.warning(
                                "No strengths identified"
                            )

                        # ======================
                        # GAPS
                        # ======================

                        st.write(
                            "### Gaps"
                        )

                        if result["gaps"]:

                            for gap in result[
                                "gaps"
                            ]:

                                st.error(gap)

                        else:

                            st.success(
                                "No gaps identified"
                            )

                        # ======================
                        # SUGGESTIONS
                        # ======================

                        st.write(
                            "### Improvement Suggestions"
                        )

                        if result[
                            "suggestions"
                        ]:

                            for suggestion in result[
                                "suggestions"
                            ]:

                                st.warning(
                                    suggestion
                                )

                        else:

                            st.success(
                                "No improvements needed"
                            )


        # ==========================================
        # TAB 3 — INTERVIEW QUESTIONS
        # ==========================================

        with tab3:

            st.header(
                "Interview Questions"
            )

            interview_questions = response[
                "interview_questions"
            ]

            if not interview_questions:

                st.warning(
                    "No interview questions generated."
                )

            else:

                for (
                    candidate,
                    questions
                ) in interview_questions.items():

                    with st.expander(
                        candidate
                    ):

                        for question in questions:

                            st.write(
                                f"• {question}"
                            )