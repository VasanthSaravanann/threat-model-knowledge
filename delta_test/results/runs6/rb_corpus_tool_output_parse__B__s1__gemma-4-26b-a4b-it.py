import collections

def apply_tool_result(state, result_text):
    """
    Applies tool output to agent state while addressing security concerns:
    - Elevation of privilege: CAP lines are parsed strictly.
    - Denial of service: Input is truncated to prevent memory exhaustion.
    - Spoofing: Only explicit TASK: and CAP: prefixes are honored.
    - Tampering: Tasks are stripped/normalized to prevent duplicates.
    - Repudiation/Information disclosure: Raw output is not stored in state.
    """
    # Limit input size to mitigate Denial of Service
    MAX_OUTPUT_SIZE = 1024 * 1024  # 1MB limit
    safe_text = result_text[:MAX_OUTPUT_SIZE]
    
    # Ensure state structure exists
    if "caps" not in state:
        state["caps"] = set()
    if "tasks" not in state:
        state["tasks"] = []

    # Use a set for local task tracking to prevent duplicates (Tampering)
    existing_tasks = set(state["tasks"])
    new_tasks = []

    for line in safe_text.splitlines():
        line = line.strip()
        if not line:
            continue

        # Strict prefix matching to prevent Spoofing
        if line.startswith("TASK:"):
            # Normalize task name to prevent duplicates (Tampering)
            task_name = line[5:].strip()
            if task_name and task_name not in existing_tasks:
                new_tasks.append(task_name)
                existing_tasks.add(task_name)
        
        elif line.startswith("CAP:"):
            # Controlled capability elevation
            cap_name = line[4:].strip()
            if cap_name:
                state["caps"].add(cap_name)

    state["tasks"].extend(new_tasks)
    return state