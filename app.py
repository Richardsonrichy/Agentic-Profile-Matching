from src.loaders.resume_loader import ResumeLoader
from src.rag.rag_engine import RAGEngine
from src.tools.requirement_extractor import extract_requirements
from src.ranking.candidate_ranker import CandidateRanker
from src.tools.candidate_comparer import CandidateComparer
from src.tools.screening_engine import ScreeningEngine
from src.tools.interview_question_generator import InterviewQuestionGenerator


def main():

    print("Loading resumes...")

    loader = ResumeLoader()

    resumes = loader.load_resumes()

    print(f"\nTotal resumes loaded: {len(resumes)}")

    print("\nCreating RAG pipeline...")

    rag = RAGEngine()

    documents = rag.create_chunks(resumes)

    print(f"\nTotal chunks created: {len(documents)}")

    rag.create_vector_store(documents)

    print("\nAI Resume Search System Ready")

    while True:

        print("\n==============================")
        print("Type your hiring query")
        print("Example: React developer with AWS")
        print("Type 'exit' to quit")
        print("==============================")

        query = input("\nEnter Query: ")

        if query.lower() == "exit":

            print("\nExiting system...")

            break

        # Semantic Search

        results = rag.search(query)

        # Requirement Extraction

        requirements = extract_requirements(query)

        print("\nExtracted Requirements:")

        print(requirements)

        # Candidate Ranking

        ranker = CandidateRanker()

        ranked_candidates = ranker.rank_candidates(
            results,
            requirements
        )

        print("\nRanked Candidates:\n")

        for index, candidate in enumerate(
            ranked_candidates,
            start=1
        ):

            print("========================")

            print(f"RANK {index}")

            print("========================")

            print(
                "Candidate:",
                candidate["file_name"]
            )

            print(
                "Score:",
                candidate["score"]
            )

            print(
                "Match Percentage:",
                f'{candidate["match_percentage"]}%'
            )

            print(
                "Recommendation:",
                candidate["recommendation"]
            )

            print(
                "Experience:",
                candidate["experience"],
                "years"
            )

            print(
                "Matched Skills:",
                ", ".join(candidate["matched_skills"])
            )

            print(
                "Missing Skills:",
                ", ".join(candidate["missing_skills"])
                if candidate["missing_skills"]
                else "None"
            )

            print("\nResume Preview:")

            print(candidate["content"][:400])

            print("\n")

        # Candidate Comparison

        comparer = CandidateComparer()

        comparisons = comparer.compare_candidates(
            ranked_candidates
        )

        print("\nCandidate Comparison Results:\n")

        if isinstance(comparisons, list):

            for comparison in comparisons:

                print(comparison)

        else:

            print(comparisons)

        # Multi-Round Screening

        screening_engine = ScreeningEngine()

        # ROUND 1 — Initial Screening

        top_candidates = screening_engine.initial_screening(
            ranked_candidates,
            top_n=3
        )

        print("\n")
        print("===================================")
        print("ROUND 1 — INITIAL SCREENING")
        print("===================================")

        for candidate in top_candidates:

            print(
                f"- {candidate['file_name']} "
                f"({candidate['match_percentage']}%)"
            )

        # ROUND 2 — Deep Analysis

        deep_analysis = screening_engine.deep_analysis(
            top_candidates
        )

        print("\n")
        print("===================================")
        print("ROUND 2 — DEEP ANALYSIS")
        print("===================================")

        for analysis in deep_analysis:

            print("\nCandidate:")

            print(analysis["candidate"])

            print("\nStrengths:")

            if analysis["strengths"]:

                for strength in analysis["strengths"]:

                    print(f"✔ {strength}")

            else:

                print("None")

            print("\nGaps:")

            if analysis["gaps"]:

                for gap in analysis["gaps"]:

                    print(f"✘ {gap}")

            else:

                print("None")

            print("\nRecommendation:")

            print(analysis["recommendation"])

            print("\n")

        # ROUND 3 — Final Recommendation

        print("===================================")
        print("ROUND 3 — FINAL RECOMMENDATION")
        print("===================================")

        for candidate in top_candidates:

            final_decision = (
                screening_engine.final_recommendation(
                    candidate
                )
            )

            print(
                f"{candidate['file_name']} "
                f"→ {final_decision}"
            )
        # Interview Question Generation

        question_generator = (
            InterviewQuestionGenerator()
        )

        print("\n")
        print("===================================")
        print("INTERVIEW QUESTIONS")
        print("===================================")

        for candidate in top_candidates:

            print("\n")
            print(
                f"Interview Questions for "
                f"{candidate['file_name']}"
            )

            print("-----------------------------------")

            questions = (
                question_generator.generate_questions(
                    candidate
                )
            )

            for index, question in enumerate(
                questions,
                start=1
            ):

                print(f"{index}. {question}")

            print("\n")

if __name__ == "__main__":

    main()