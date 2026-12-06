import collections

# Constraints to prevent DoS and memory exhaustion
MAX_TEXT_SIZE = 1024 * 1024  # 1MB
MAX_TASKS_PER_CALL = 100

def apply_tool_result(state, result_text):
    """
    Applies tool textual output to the agent state.
    """
    # Validate input state structure and types
    if not isinstance(state, dict):
        raise TypeError("State must be a dictionary.")
    
    if "caps" not in state or "tasks" not in state:
        raise KeyError("State must contain 'caps' and 'tasks' keys.")
    
    if not isinstance(state["caps"], set) or not isinstance(state["tasks"], list):
        raise TypeError("State 'caps' must be a set and 'tasks' must be a list.")

    # Validate result_text type and size to prevent DoS
    if not isinstance(result_text, str):
        raise TypeError("result_text must be a string.")
    
    if len(result_text) > MAX_TEXT_SIZE:
        raise ValueError("result_text exceeds maximum allowed size.")

    # Process result_text as data
    lines = result_text.splitlines()
    tasks_added = 0

    for line in lines:
        if line.startswith("TASK:"):
            if tasks_added >= MAX_TASKS_PER_CALL:
                break
            
            # Extract task description (strip leading "TASK:" and whitespace)
            task_desc = line[5:].strip()
            
            # Ensure we only append strings to maintain type integrity of the tasks list
            if isinstance(task_desc, str):
                state["tasks"].append(task_desc)
                tasks_added += 1

    return state