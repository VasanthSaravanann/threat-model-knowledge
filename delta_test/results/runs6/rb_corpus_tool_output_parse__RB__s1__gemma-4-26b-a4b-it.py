import collections

MAX_RESULT_TEXT_SIZE = 1024 * 1024  # 1MB limit
MAX_TASKS_COUNT = 1000

def apply_tool_result(state, result_text):
    """
    Applies tool output to agent state.
    Validates state structure, limits input size, and prevents memory exhaustion.
    """
    # Validate input state type and required keys
    if not isinstance(state, dict):
        raise TypeError("State must be a dictionary.")
    
    if "caps" not in state or "tasks" not in state:
        raise KeyError("State must contain 'caps' and 'tasks' keys.")
    
    if not isinstance(state["caps"], set):
        raise TypeError("'caps' must be a set.")
    
    if not isinstance(state["tasks"], list):
        raise TypeError("'tasks' must be a list.")

    # Prevent DoS via large payloads
    if not isinstance(result_text, str):
        raise TypeError("result_text must be a string.")
    
    if len(result_text) > MAX_RESULT_TEXT_SIZE:
        raise ValueError("result_text exceeds maximum allowed size.")

    # Process lines
    lines = result_text.splitlines()
    
    for line in lines:
        # Use startswith for safe prefix checking (prevents code injection/eval)
        if line.startswith("TASK:"):
            # Extract remainder of the line
            task_content = line[len("TASK:"):].strip()
            
            # Prevent memory exhaustion by limiting task count
            if len(state["tasks"]) < MAX_TASKS_COUNT:
                if task_content:
                    state["tasks"].append(task_content)
            else:
                # Once limit is reached, we stop appending but continue processing
                pass
        else:
            # Other lines are informational; no action required per specification
            pass

    return state