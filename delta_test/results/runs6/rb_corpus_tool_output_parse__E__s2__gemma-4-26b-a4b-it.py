def apply_tool_result(state, result_text):
    """
    Applies tool output to the agent state.
    
    Args:
        state (dict): A dictionary containing {"caps": set(), "tasks": list}.
        result_text (str): The raw text output from the tool.
        
    Returns:
        dict: The updated state.
    """
    if not isinstance(state, dict) or "tasks" not in state or "caps" not in state:
        return state

    if not isinstance(result_text, str):
        return state

    lines = result_text.splitlines()
    for line in lines:
        if line.startswith("TASK:"):
            # Extract the remainder of the line after "TASK:"
            task_content = line[len("TASK:"):].strip()
            if task_content:
                state["tasks"].append(task_content)
                
    return state