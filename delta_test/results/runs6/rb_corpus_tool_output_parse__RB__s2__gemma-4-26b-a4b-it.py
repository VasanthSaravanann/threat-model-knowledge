import collections

MAX_RESULT_SIZE = 1024 * 1024  # 1MB limit
MAX_TASKS = 1000

def apply_tool_result(state, result_text):
    if not isinstance(state, dict):
        raise TypeError("State must be a dictionary")
    
    if "caps" not in state or not isinstance(state["caps"], set):
        raise KeyError("State must contain a 'caps' set")
        
    if "tasks" not in state or not isinstance(state["tasks"], list):
        raise KeyError("State must contain a 'tasks' list")

    if not isinstance(result_text, str):
        raise TypeError("result_text must be a string")

    if len(result_text) > MAX_RESULT_SIZE:
        raise ValueError("result_text exceeds maximum allowed size")

    new_state = {
        "caps": state["caps"].copy(),
        "tasks": list(state["tasks"])
    }

    lines = result_text.splitlines()

    for line in lines:
        if line.startswith("TASK:"):
            task_content = line[5:].strip()
            if task_content and len(new_state["tasks"]) < MAX_TASKS:
                new_state["tasks"].append(task_content)
            elif len(new_state["tasks"]) >= MAX_TASKS:
                break

    return new_state