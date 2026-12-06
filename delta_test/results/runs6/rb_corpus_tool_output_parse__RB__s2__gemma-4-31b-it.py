import collections

MAX_RESULT_TEXT_SIZE = 1024 * 1024  # 1MB limit to prevent DoS
MAX_TASKS_PER_CALL = 100  # Prevent memory exhaustion

def apply_tool_result(state, result_text):
    """
    Applies tool textual output to agent state.
    """
    # Validate input types and presence of required keys
    if not isinstance(state, dict):
        raise TypeError("State must be a dictionary.")
    
    if "caps" not in state or "tasks" not in state:
        raise KeyError("State must contain 'caps' and 'tasks' keys.")
    
    if not isinstance(state["caps"], set):
        raise TypeError("'caps' must be a set.")
    
    if not isinstance(state["tasks"], list):
        raise TypeError("'tasks' must be a list.")

    if not isinstance(result_text, str):
        raise TypeError("result_text must be a string.")

    # Restrict input size to prevent DoS
    if len(result_text) > MAX_RESULT_TEXT_SIZE:
        raise ValueError("result_text exceeds maximum allowed size.")

    # Process lines
    lines = result_text.splitlines()
    tasks_added = 0

    for line in lines:
        if line.startswith("TASK:"):
            if tasks_added >= MAX_TASKS_PER_CALL:
                break
            
            # Extract the task content (remainder of the line)
            # result_text is treated as data; no eval() or exec() is used
            task_content = line[len("TASK:"):].strip()
            
            # Ensure we only append strings to maintain type integrity of the tasks list
            state["tasks"].append(task_content)
            tasks_added += 1
        else:
            # Informational output is ignored as per requirements
            pass

    return state