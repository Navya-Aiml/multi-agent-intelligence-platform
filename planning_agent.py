def planning_agent(analysis_data):
    plan = []

    if not analysis_data:
        return plan

    sections = [
        ("Identify Key Concepts", analysis_data[:3]),
        ("Review Supporting Details", analysis_data[3:6]),
        ("Study Examples and Applications", analysis_data[6:10])
    ]

    for task, content in sections:
        if content:
            plan.append({
                "task": task,
                "content": "\n".join(content),
                "priority": "High" if len(plan) == 0 else "Medium"
            })

    return plan