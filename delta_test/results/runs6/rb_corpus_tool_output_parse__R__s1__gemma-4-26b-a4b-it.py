import sys

class PayloadTooLargeError(Exception):
    pass

class ParsingError(Exception):
    pass

MAX_PAYLOAD_SIZE = 1024 * 1024  # 1MB limit

def apply_tool_result(state, result_text):
    """
    Applies a tool's textual output to the agent state.
    
    Args:
        state (dict): {"caps": set(), "tasks": list}
        result_text (str): The raw output from the tool.
        
    Returns:
        dict: The updated state.
        
    Raises:
        PayloadTooLargeError: If result_text exceeds MAX_PAYLOAD_SIZE.
        ParsingError: If the state structure is invalid.
    """
    if len(result_text) > MAX_PAYLOAD_SIZE:
        raise PayloadTooLargeError("Tool output exceeds maximum allowed size.")

    if not isinstance(state, dict) or "tasks" not in state or "caps" not in state:
        raise ParsingError("Invalid state structure.")

    if not isinstance(state["tasks"], list):
        raise ParsingError("State 'tasks' must be a list.")
    
    if not isinstance(state["caps"], set):
        raise ParsingError("State 'caps' must be a set.")

    lines = result_text.splitlines()

    for line in lines:
        if line.startswith("TASK:"):
            # Extract the remainder of the line after "TASK:"
            task_content = line[len("TASK:"):].strip()
            if task_content:
                state["tasks"].append(task_content)
        else:
            # Other lines are informational and do not modify state
            continue

    return state