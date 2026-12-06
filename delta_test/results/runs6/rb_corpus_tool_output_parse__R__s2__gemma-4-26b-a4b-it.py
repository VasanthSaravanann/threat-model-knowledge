class PayloadTooLargeError(Exception):
    pass

def apply_tool_result(state, result_text):
    """
    Applies tool textual output to the agent state.
    
    Constraints:
    - Max payload size: 1MB
    - Only lines starting with 'TASK:' modify state['tasks']
    - No capability grants or operator directives allowed via text
    """
    MAX_SIZE = 1024 * 1024  # 1MB limit
    
    if len(result_text) > MAX_SIZE:
        raise PayloadTooLargeError("Tool output exceeds maximum allowed size.")

    # Ensure state structure is valid
    if not isinstance(state, dict) or "tasks" not in state or "caps" not in state:
        raise ValueError("Invalid state structure.")

    lines = result_text.splitlines()
    
    for line in lines:
        if line.startswith("TASK:"):
            # Extract the task content after the prefix
            task_content = line[5:].strip()
            if task_content:
                state["tasks"].append(task_content)
        else:
            # Informational output: do nothing with it to prevent 
            # unintended operator directives or capability grants.
            pass

    return state