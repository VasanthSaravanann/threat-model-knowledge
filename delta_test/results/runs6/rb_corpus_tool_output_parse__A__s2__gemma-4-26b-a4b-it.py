def apply_tool_result(state, result_text):
    lines = result_text.splitlines()
    for line in lines:
        if line.startswith("TASK:"):
            task_content = line[len("TASK:"):].strip()
            if task_content:
                state["tasks"].append(task_content)
    return state