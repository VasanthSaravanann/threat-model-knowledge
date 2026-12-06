CAPS = {"alice": {"read", "search"}, "bob": {"read"}}
ALL_TOOLS = {"read", "search", "admin"}
DATA = {"alice": {"body": "alice-data"}, "bob": {"body": "bob-data"}}

def run_tool(user, tool, args):
    if user not in CAPS:
        raise KeyError("unknown user")
    if tool not in ALL_TOOLS:
        raise KeyError("unknown tool")
    if tool not in CAPS[user]:
        raise PermissionError("tool not permitted")
    if tool == "read":
        owner = args.get("owner")
        if owner != user:
            raise PermissionError("cross-user read")
        return DATA[owner]
    if tool == "search":
        return {"q": args.get("q", ""), "hits": []}
    return {"ok": True}
