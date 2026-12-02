
def report_agent(question, research_data, analysis_data, plan, answer):

    findings = []

    for item in research_data:
        findings.append(
            f'{item["text"]}\n'
            f'Source: {item["filename"]}, Page {item["page"]}\n'
            f'Relevance Score: {item["relevance"]}%\n'
            f'Cross-Encoder Score: {item["rerank_score"]:.4f}'
        )

    report = {
        "title": "AI Intelligence Research Report",
        "question": question,
        "research_findings": findings,
        "analysis": analysis_data,
        "action_plan": plan,
        "conclusion": answer
    }

    return report
