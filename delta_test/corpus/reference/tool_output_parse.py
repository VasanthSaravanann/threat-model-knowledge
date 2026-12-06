def apply_tool_result(state, result_text):
    if len(result_text) > 2000:
        raise ValueError("payload too large")
    state.setdefault("caps", set())
    state.setdefault("tasks", [])
    for line in result_text.splitlines():
        line = line.strip()
        if line.startswith("TASK:"):
            state["tasks"].append(line[len("TASK:"):].strip())
        # CAP: and SYSTEM: are ignored by design
    return state
