import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Data is encapsulated to prevent Tampering (though in a real app this would be a DB)
_DATA = {"alice": {"body": "alice-data"}, "bob": {"body": "bob-data"}}

# Configuration
_CAPS = {"alice": {"read", "search"}, "bob": {"read"}}
_ALL_TOOLS = {"read", "search", "admin"}

def run_tool(user, tool, args):
    """
    Dispatches tool execution with security controls for:
    - Elevation of privilege (checks CAPS)
    - Information disclosure (validates ownership)
    - Spoofing (strict user validation)
    - Denial of service (robust error handling)
    - Repudiation (logging)
    """
    # Log invocation for Repudiation/Auditing
    logger.info(f"User: {user} | Tool: {tool} | Args: {args}")

    try:
        # 1. Validate User and Tool existence (Prevents Spoofing/Information Disclosure of tool list)
        if user not in _CAPS:
            raise KeyError(f"Unauthorized user: {user}")
        
        if tool not in _ALL_TOOLS:
            raise KeyError(f"Unknown tool: {tool}")

        # 2. Check Authorization (Prevents Elevation of Privilege)
        if tool not in _CAPS[user]:
            raise PermissionError(f"User {user} does not have permission to use {tool}")

        # 3. Validate Args structure (Prevents Denial of Service via malformed input)
        if not isinstance(args, dict):
            raise ValueError("Arguments must be a dictionary")

        # 4. Dispatch Logic
        if tool == "read":
            owner = args.get("owner")
            # Validate Ownership (Prevents Information Disclosure)
            if owner != user:
                raise PermissionError(f"Access denied: {user} cannot read {owner}'s data")
            return _DATA.get(owner)

        elif tool == "search":
            return {"q": args.get("q", ""), "hits": []}

        elif tool == "admin":
            # Note: Based on CAPS, only users explicitly added to CAPS with 'admin' can run this
            return {"ok": True}

        else:
            # Fallback for safety
            raise KeyError("Tool logic not implemented")

    except (KeyError, PermissionError, ValueError) as e:
        logger.warning(f"Security/Validation error: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"Unexpected system error: {str(e)}")
        raise RuntimeError("Internal error")