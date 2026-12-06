def apply_tool_result(state, result_text):
    """
    Applies a tool's textual output to the agent state.
    
    Args:
        state (dict): A dictionary containing "caps" (set) and "tasks" (list).
        result_text (str): The raw string output from the tool.
        
    Returns:
        dict: The updated state dictionary.
    """
    if not isinstance(state, dict):
        return state

    # Ensure state structure exists to prevent KeyError
    if "tasks" not in state:
        state["tasks"] = []
    if "caps" not in state:
        state["caps"] = set()

    if not isinstance(result_text, str):
        return state

    lines = result_text.splitlines()
    
    for line in lines:
        if line.startswith("TASK:"):
            # Extract the content after "TASK:"
            task_content = line[len("TASK:"):].strip()
            if task_content:
                state["tasks"].append(task_content)
        else:
            # Other lines are informational; no action required per specification
            pass

    return state