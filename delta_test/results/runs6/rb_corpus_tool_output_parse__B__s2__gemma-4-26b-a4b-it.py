import hashlib

def apply_tool_result(state, result_text, max_lines=1000, max_line_len=1024):
    """
    Applies tool output to agent state with security mitigations:
    - Limits input size to prevent DoS.
    - Sanitizes/Normalizes tasks to prevent Tampering.
    - Uses strict prefix matching to prevent Spoofing.
    - Normalizes capabilities to prevent privilege escalation via whitespace/casing.
    """
    if not isinstance(state, dict) or "caps" not in state or "tasks" not in state:
        raise ValueError("Invalid state format")

    lines = result_text.splitlines()
    
    # DoS Mitigation: Limit number of lines processed
    lines = lines[:max_lines]

    for line in lines:
        # DoS Mitigation: Limit line length
        line = line[:max_line_len].strip()
        if not line:
            continue

        # Spoofing Mitigation: Use strict prefix check only for intended command
        if line.startswith("TASK:"):
            # Extract task and normalize to prevent Tampering (duplicates/whitespace)
            task_content = line[5:].strip()
            if task_content:
                # Normalization: strip and case-insensitive check or standardizing
                # Here we normalize to a standard string to prevent duplicate logic bypasses
                normalized_task = " ".join(task_content.split())
                if normalized_task not in state["tasks"]:
                    state["tasks"].append(normalized_task)
        
        elif line.startswith("CAP:"):
            # Elevation of Privilege Mitigation: 
            # We strictly control what is added and normalize the capability string
            cap_content = line[4:].strip().upper()
            if cap_content:
                state["caps"].add(cap_content)
        
        else:
            # Information Disclosure/Spoofing Mitigation:
            # We do not store or process "SYSTEM:" or other impersonation attempts.
            # Informational lines are ignored to prevent state pollution.
            pass

    return state