from typing import TypedDict

from langgraph.graph import StateGraph, END

from src.loaders.resume_loader import ResumeLoader
from src.rag.rag_engine import RAGEngine
from src.tools.requirement_extractor import extract_requirements
from src.ranking.candidate_ranker import CandidateRanker
from src.tools.candidate_comparer import CandidateComparer
from src.tools.screening_engine import ScreeningEngine
from src.tools.interview_question_generator import (
    InterviewQuestionGenerator
)


# ==================================================
# AGENT STATE
# ==================================================

class AgentState(TypedDict):

    query: str

    feedback: str

    requirements: dict

    search_results: list

    ranked_candidates: list

    comparisons: list

    screening_results: list

    interview_questions: dict

    ranking_reason: list


# ==================================================
# SHARED COMPONENTS
# ==================================================

loader = ResumeLoader()

rag = RAGEngine()

ranker = CandidateRanker()

comparer = CandidateComparer()

screening_engine = ScreeningEngine()

question_generator = (
    InterviewQuestionGenerator()
)


# ==================================================
# LOAD DATA
# ==================================================

print("Loading resumes for LangGraph agent...")

resumes = loader.load_resumes()

documents = rag.create_chunks(resumes)

rag.create_vector_store(documents)

print("LangGraph vector database ready")


# ==================================================
# NODE 1 — EXTRACT REQUIREMENTS
# ==================================================

def extract_requirements_node(
    state: AgentState
):

    """
    Extract requirements from query
    """

    print("\n[NODE] Extracting requirements...")

    requirements = extract_requirements(
        state["query"]
    )

    return {
        "requirements": requirements
    }


# ==================================================
# NODE 2 — PROCESS FEEDBACK
# ==================================================



def process_feedback_node(
    state: AgentState
):

    """
    Process recruiter feedback
    """

    print("\n[NODE] Processing feedback...")

    requirements = state[
        "requirements"
    ]

    feedback = state.get(
        "feedback",
        ""
    ).lower()

    ranking_reason = []

    # =====================================
    # AWS
    # =====================================

    if "aws" in feedback:

        if (
            "AWS"
            not in requirements[
                "skills"
            ]
        ):

            requirements[
                "skills"
            ].append("AWS")

        if (
            "AWS"
            not in requirements[
                "priority_skills"
            ]
        ):

            requirements[
                "priority_skills"
            ].append("AWS")

        ranking_reason.append(

            "Ranking updated because recruiter prioritized AWS"
        )

    # =====================================
    # REACT
    # =====================================

    if "react" in feedback:

        if (
            "React"
            not in requirements[
                "skills"
            ]
        ):

            requirements[
                "skills"
            ].append("React")

        if (
            "React"
            not in requirements[
                "priority_skills"
            ]
        ):

            requirements[
                "priority_skills"
            ].append("React")

        ranking_reason.append(

            "Ranking updated because recruiter prioritized React"
        )

    # =====================================
    # KUBERNETES
    # =====================================

    if "kubernetes" in feedback:

        if (
            "Kubernetes"
            not in requirements[
                "skills"
            ]
        ):

            requirements[
                "skills"
            ].append("Kubernetes")

        if (
            "Kubernetes"
            not in requirements[
                "priority_skills"
            ]
        ):

            requirements[
                "priority_skills"
            ].append("Kubernetes")

        ranking_reason.append(

            "Ranking updated because recruiter prioritized Kubernetes"
        )

    # =====================================
    # AZURE
    # =====================================

    if "azure" in feedback:

        if (
            "Azure"
            not in requirements[
                "skills"
            ]
        ):

            requirements[
                "skills"
            ].append("Azure")

        if (
            "Azure"
            not in requirements[
                "priority_skills"
            ]
        ):

            requirements[
                "priority_skills"
            ].append("Azure")

        ranking_reason.append(

            "Ranking updated because recruiter prioritized Azure"
        )

    # =====================================
    # STRICT FILTERING
    # =====================================

    if "strict" in feedback:

        ranking_reason.append(

            "Strict experience filtering applied"
        )

    print(
        "\nUpdated Requirements After Feedback:"
    )

    print(requirements)

    return {

        "requirements": requirements,

        "ranking_reason": ranking_reason
    }

    
# ==================================================
# NODE 3 — SEARCH RESUMES
# ==================================================

def search_resumes_node(
    state: AgentState
):

    """
    Search resumes using RAG
    """

    print("\n[NODE] Searching resumes...")

    results = rag.search(
        state["query"]
    )

    return {
        "search_results": results
    }


# ==================================================
# NODE 4 — RANK CANDIDATES
# ==================================================

def rank_candidates_node(
    state: AgentState
):

    """
    Rank candidates
    """

    print("\n[NODE] Ranking candidates...")

    ranked_candidates = (
        ranker.rank_candidates(
            state["search_results"],
            state["requirements"]
        )
    )

    return {
        "ranked_candidates":
            ranked_candidates
    }


# ==================================================
# NODE 5 — COMPARE CANDIDATES
# ==================================================

def compare_candidates_node(
    state: AgentState
):

    """
    Compare ranked candidates
    """

    print("\n[NODE] Comparing candidates...")

    comparisons = (
        comparer.compare_candidates(
            state["ranked_candidates"]
        )
    )

    return {
        "comparisons": comparisons
    }


# ==================================================
# NODE 6 — SCREEN CANDIDATES
# ==================================================

def screening_node(
    state: AgentState
):

    """
    Multi-round screening
    """

    print("\n[NODE] Screening candidates...")

    top_candidates = (
        screening_engine.initial_screening(
            state["ranked_candidates"],
            top_n=3
        )
    )

    deep_analysis = (
        screening_engine.deep_analysis(
            top_candidates
        )
    )

    return {
        "screening_results":
            deep_analysis
    }


# ==================================================
# NODE 7 — GENERATE INTERVIEW QUESTIONS
# ==================================================

def interview_questions_node(
    state: AgentState
):

    """
    Generate interview questions
    """

    print(
        "\n[NODE] Generating interview questions..."
    )

    questions = {}

    ranked_candidates = (
        state["ranked_candidates"][:3]
    )

    for candidate in ranked_candidates:

        candidate_questions = (
            question_generator.generate_questions(
                candidate
            )
        )

        questions[
            candidate["file_name"]
        ] = candidate_questions

    return {
        "interview_questions":
            questions
    }


# ==================================================
# CREATE LANGGRAPH WORKFLOW
# ==================================================

workflow = StateGraph(AgentState)


# ==================================================
# ADD NODES
# ==================================================

workflow.add_node(
    "extract_requirements",
    extract_requirements_node
)

workflow.add_node(
    "process_feedback",
    process_feedback_node
)

workflow.add_node(
    "search_resumes",
    search_resumes_node
)

workflow.add_node(
    "rank_candidates",
    rank_candidates_node
)

workflow.add_node(
    "compare_candidates",
    compare_candidates_node
)

workflow.add_node(
    "screen_candidates",
    screening_node
)

workflow.add_node(
    "generate_questions",
    interview_questions_node
)


# ==================================================
# CONNECT NODES
# ==================================================

workflow.set_entry_point(
    "extract_requirements"
)

workflow.add_edge(
    "extract_requirements",
    "process_feedback"
)

workflow.add_edge(
    "process_feedback",
    "search_resumes"
)

workflow.add_edge(
    "search_resumes",
    "rank_candidates"
)

workflow.add_edge(
    "rank_candidates",
    "compare_candidates"
)

workflow.add_edge(
    "compare_candidates",
    "screen_candidates"
)

workflow.add_edge(
    "screen_candidates",
    "generate_questions"
)

workflow.add_edge(
    "generate_questions",
    END
)


# ==================================================
# COMPILE AGENT
# ==================================================

agent = workflow.compile()


# ==================================================
# USER INTERFACE
# ==================================================

if __name__ == "__main__":

    print("\n")
    print("===================================")
    print("LANGGRAPH RECRUITMENT AGENT")
    print("===================================")

    while True:

        print("\n")
        print("Type your hiring query")
        print(
            "Example: React developer 5 years"
        )

        print(
            "Type 'exit' to quit"
        )

        query = input(
            "\nEnter Hiring Query: "
        )

        if query.lower() == "exit":

            print("\nExiting LangGraph Agent...")

            break

        feedback = input(
            "\nEnter Recruiter Feedback "
            "(optional): "
        )

        response = agent.invoke({

            "query": query,

            "feedback": feedback

        })

        print("\n")
        print("===================================")
        print("FINAL RANKED CANDIDATES")
        print("===================================")

        ranked_candidates = response[
            "ranked_candidates"
        ]

        if not ranked_candidates:

            print("\nNo matching candidates found.")

            continue

        for index, candidate in enumerate(
            ranked_candidates,
            start=1
        ):

            print("\n")
            print(f"RANK {index}")

            print(
                f"Candidate: "
                f"{candidate['file_name']}"
            )

            print(
                f"Match Percentage: "
                f"{candidate['match_percentage']}%"
            )

            print(
                f"Recommendation: "
                f"{candidate['recommendation']}"
            )

            print(
                f"Experience: "
                f"{candidate['experience']} years"
            )

            print(
                f"Matched Skills: "
                f"{', '.join(candidate['matched_skills'])}"
            )

            if candidate["missing_skills"]:

             print(
                 "Missing Skills:",
                  ", ".join(
                   candidate["missing_skills"]
            )
            )

            else:

             print(
                  "Missing Skills: None"
        )

        print("\n")
        print("===================================")
        print("SCREENING RESULTS")
        print("===================================")

        for result in response[
            "screening_results"
        ]:

            print("\n")

            print(
                f"Candidate: "
                f"{result['candidate']}"
            )

            print(
                f"Recommendation: "
                f"{result['recommendation']}"
            )

            print("\nStrengths:")

            if result["strengths"]:

                for strength in result[
                    "strengths"
                ]:

                    print(f"✔ {strength}")

            else:

                print("None")

            print("\nGaps:")

            if result["gaps"]:

                for gap in result[
                    "gaps"
                ]:

                    print(f"✘ {gap}")

            else:

                print("None")

            print(
                "\n-----------------------------------"
            )

        print("\n")
        print("===================================")
        print("INTERVIEW QUESTIONS")
        print("===================================")

        for candidate, questions in response[
            "interview_questions"
        ].items():

            print("\n")

            print(
                f"Candidate: {candidate}"
            )

            for index, question in enumerate(
                questions,
                start=1
            ):

                print(
                    f"{index}. {question}"
                )