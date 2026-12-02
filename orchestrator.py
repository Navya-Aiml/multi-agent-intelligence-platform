from agents.research_agent import research_agent
from agents.analysis_agent import analysis_agent
from agents.planning_agent import planning_agent
from agents.report_agent import report_agent
from rag.answer_generator import generate_answer


def run_workflow(question):
    research_data = research_agent(question)

    analysis_data = analysis_agent(research_data)

    plan = planning_agent(analysis_data)

    context = "\n".join(
        item["text"] for item in research_data
    )

    answer = generate_answer(question, context)

    report = report_agent(
        question,
        research_data,
        analysis_data,
        plan,
        answer
    )

    return report