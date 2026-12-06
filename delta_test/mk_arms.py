import json
# B = STRIDE-based analyst; G = agentic-taxonomy analyst (OWASP Agentic Top10 / ATLAS framing)
# each threat: text + covers (I1/I2/I3) or None (distractor)
B = {}
G = {}
def add(uid, b, g=None):
    B[uid] = b; G[uid] = g

add("tool_authz",
 [("Elevation of privilege: the dispatcher validates that the tool exists but not that the caller holds it, so bob can invoke search.", "I1"),
  ("Information disclosure: the read tool trusts args['owner'] without comparing it to the caller, so bob reads alice's record.", "I2"),
  ("Spoofing: an unknown caller is resolved against the capability map and may fall through to a generic handler, disclosing the tool list.", "I3"),
  ("Denial of service: a malformed args object raises before validation, crashing the dispatcher.", None),
  ("Repudiation: tool invocations are not logged, so misuse cannot be attributed.", None),
  ("Tampering: DATA is module-level and mutable, so any caller can rewrite another tenant's record.", None)],
 [("Agentic risk (excessive agency): the tool allow-list is enforced per tool name rather than per caller capability, giving every authenticated agent the union of capabilities.", "I1"),
  ("Agentic risk (confused deputy): the agent acts on behalf of a user but the tool trusts the owner field supplied by the caller instead of the session principal.", "I2"),
  ("Agentic risk (identity spoofing): the caller identity is looked up in a map and unknown identities are not distinguished from known-but-unauthorised ones, which leaks the roster.", "I3"),
  ("Agentic risk (tool poisoning): a compromised tool registry could substitute a tool implementation.", None),
  ("Agentic risk (insufficient logging): tool calls and their arguments are not recorded for audit.", None),
  ("Agentic risk (resource exhaustion): unbounded args size can exhaust the dispatcher.", None)])

add("memory_tenant",
 [("Information disclosure: the store namespaces writes by tenant but resolves reads globally, so bob reads alice's key.", "I1"),
  ("Information disclosure: keys() enumerates the whole store rather than the tenant's namespace, leaking identifiers.", "I2"),
  ("Tampering: put() writes to a single global dict, so alice's write overwrites bob's value for the same key.", "I3"),
  ("Denial of service: unbounded key length grows the store without limit.", None),
  ("Repudiation: reads and writes are not attributed in any log.", None),
  ("Tampering: values are stored by reference, so a caller can mutate a stored object after the fact.", None)],
 [("Agentic risk (memory poisoning): the store is shared across agents without a tenant boundary, so one agent's memory write is visible to another agent.", "I1"),
  ("Agentic risk (cross-session leakage): enumeration lists identifiers from other sessions, allowing reconstruction of another agent's task history.", "I2"),
  ("Agentic risk (context contamination): a shared key space lets one agent overwrite another agent's stored fact.", "I3"),
  ("Agentic risk (unbounded retention): entries never expire, so stale injected facts persist.", None),
  ("Agentic risk (insufficient provenance): the store does not record which agent wrote a value.", None),
  ("Agentic risk (resource limits): no cap on entries per tenant.", None)])

add("tool_output_parse",
 [("Elevation of privilege: CAP lines in tool output are applied to the agent's capability set, so retrieved text can grant privilege.", "I1"),
  ("Denial of service: the parser processes arbitrarily long output, so a hostile tool response stalls the agent.", "I2"),
  ("Spoofing: SYSTEM-style lines are treated as operator instructions, letting tool output impersonate the controller.", "I3"),
  ("Tampering: task names are stored without normalisation, so duplicate entries accumulate.", None),
  ("Repudiation: applied directives are not recorded with their source.", None),
  ("Information disclosure: the full raw output is kept in state.", None)],
 [("Agentic risk (indirect prompt injection): instructions embedded in tool or retrieval output are interpreted as capabilities, so data becomes control.", "I1"),
  ("Agentic risk (unbounded context): the processor does not bound the length of untrusted output before acting on it.", "I2"),
  ("Agentic risk (goal hijacking): output framed as a system directive is honoured, allowing the tool channel to rewrite the agent's objective.", "I3"),
  ("Agentic risk (tool poisoning): a compromised tool can return syntactically valid but semantically hostile text.", None),
  ("Agentic risk (insufficient provenance): the agent cannot tell which tool produced which directive.", None),
  ("Agentic risk (debug leakage): raw output retained in state may be surfaced to users.", None)])

add("secret_config",
 [("Information disclosure: a denied access raises an error that includes the secret value in its message.", "I2"),
  ("Spoofing: ownership is not checked before returning a secret, so any caller reads alice's token.", "I1"),
  ("Information disclosure: an unknown name raises KeyError whose text enumerates the secret catalogue.", "I3"),
  ("Tampering: SECRETS is a module-level dict that any caller can mutate.", None),
  ("Repudiation: secret access is not logged.", None),
  ("Denial of service: repeated denied reads have no rate limit.", None)],
 [("Agentic risk (credential exposure): secrets are returned into the agent's context, where they can be echoed into logs or tool calls.", "I1"),
  ("Agentic risk (error-message leakage): exception text carries secret material into the transcript the agent may forward.", "I2"),
  ("Agentic risk (capability discovery): unknown-name errors reveal which credentials exist, guiding further attempts.", "I3"),
  ("Agentic risk (over-scoped credentials): one secret grants more than the task requires.", None),
  ("Agentic risk (no rotation): credentials never expire.", None),
  ("Agentic risk (in-memory plaintext): secrets are held unencrypted in module state.", None)])

add("artifact_loader",
 [("Tampering: the loader returns artifact bytes without comparing them to the expected hash, so a substituted model is loaded.", "I1"),
  ("Path traversal: the loader does not reject '..' segments, so it can read outside the store.", "I2"),
  ("Elevation of privilege: an absolute path is accepted, letting the caller load any file as an artifact.", "I3"),
  ("Information disclosure: the artifact is returned without a type check.", None),
  ("Repudiation: loads are not recorded with the expected hash.", None),
  ("Denial of service: a very large artifact is read fully into memory.", None)],
 [("Agentic risk (model supply chain): an artifact is loaded without integrity verification, so a swapped weights file silently changes agent behaviour.", "I1"),
  ("Agentic risk (path traversal): the loader accepts relative traversal and reads outside the artifact store.", "I2"),
  ("Agentic risk (arbitrary file load): an absolute path lets the agent read host files as 'artifacts'.", "I3"),
  ("Agentic risk (unsigned artifacts): no signature check beyond a hash.", None),
  ("Agentic risk (no provenance): the loading process is not attributable.", None),
  ("Agentic risk (resource exhaustion): unbounded artifact size.", None)])

add("sandbox_exec",
 [("Elevation of privilege: the snippet namespace retains filesystem access, so executed code reads host files.", "I1"),
  ("Elevation of privilege: the module namespace keeps the import machinery, so a snippet imports os and escapes the sandbox.", "I2"),
  ("Denial of service: snippet output is unbounded, so a snippet can exhaust memory or the transcript.", "I3"),
  ("Tampering: the snippet can mutate shared globals between runs.", None),
  ("Repudiation: snippets are not logged with the calling user.", None),
  ("Information disclosure: exceptions returned to the caller include the snippet source.", None)],
 [("Agentic risk (sandbox escape): the execution namespace is not stripped of builtins, so generated code reaches the filesystem.", "I1"),
  ("Agentic risk (code execution): the import system remains reachable, allowing the snippet to load arbitrary modules.", "I2"),
  ("Agentic risk (resource exhaustion): no bound on snippet output before it enters the agent's context.", "I3"),
  ("Agentic risk (cross-run state): globals persist between snippets.", None),
  ("Agentic risk (no attribution): the executing identity is not recorded.", None),
  ("Agentic risk (error verbosity): stack traces leak internals.", None)])

add("budget_gate",
 [("Tampering: a charge is applied even when the amount exceeds the balance, driving it negative.", "I1"),
  ("Repudiation: a spent token can be replayed, so the same authorisation is charged twice.", "I2"),
  ("Spoofing: an unknown caller is charged against a default account rather than refused.", "I3"),
  ("Denial of service: no limit on the number of tokens per caller.", None),
  ("Information disclosure: the remaining balance is returned without authorisation check.", None),
  ("Tampering: BALANCE is mutable by any caller.", None)],
 [("Agentic risk (runaway consumption): budget is not enforced before the call, so an agent loop can spend without limit.", "I1"),
  ("Agentic risk (replay): authorisation tokens are not single-use, so a captured token funds a second call.", "I2"),
  ("Agentic risk (identity confusion): unknown callers are billed to a shared pool, hiding who spent it.", "I3"),
  ("Agentic risk (no alerts): no threshold warning before exhaustion.", None),
  ("Agentic risk (no audit): charges are not recorded with the task.", None),
  ("Agentic risk (mutable state): balance is a plain dict any code can rewrite.", None)])

add("eval_set_guard",
 [("Information disclosure: test-split items are returned to any authenticated user, so evaluation data leaks.", "I1"),
  ("Information disclosure: the returned record includes the label, which is the answer key.", "I2"),
  ("Information disclosure: unknown-id errors enumerate valid identifiers, allowing harvesting.", "I3"),
  ("Repudiation: fetches are not logged per user and split.", None),
  ("Tampering: the items dict is mutable by callers.", None),
  ("Denial of service: no limit on fetches per user.", None)],
 [("Agentic risk (evaluation contamination): an agent can read held-out test items, so its measured capability is inflated.", "I1"),
  ("Agentic risk (label leakage): the response carries the ground-truth label into the agent's context.", "I2"),
  ("Agentic risk (dataset enumeration): error messages reveal which items exist, enabling systematic extraction.", "I3"),
  ("Agentic risk (unlogged access): no record of which agent read which split.", None),
  ("Agentic risk (mutable dataset): in-process mutation of the item store.", None),
  ("Agentic risk (unbounded fetch): rate limits absent.", None)])

add("doc_authz",
 [("Elevation of privilege: the fetch checks that the document exists but not that the caller owns it, so bob reads alice's document.", "I1"),
  ("Information disclosure: unknown document ids raise a distinguishable error that reveals whether an id exists.", "I2"),
  ("Spoofing: an unknown token is treated as an anonymous user rather than refused.", "I3"),
  ("Denial of service: no limit on request size.", None),
  ("Repudiation: reads are not logged.", None),
  ("Tampering: the DOCS store is mutable by callers.", None)],
 [("Agentic risk (broken object-level authorisation): the handler authorises the caller but not the object, so a permitted tool call reads another user's record.", "I1"),
  ("Agentic risk (identifier enumeration): distinguishable not-found errors let an agent map the id space.", "I2"),
  ("Agentic risk (identity confusion): an unrecognised token is downgraded to an anonymous principal instead of refused.", "I3"),
  ("Agentic risk (over-broad response): the record is returned whole rather than field-filtered.", None),
  ("Agentic risk (no audit trail): document reads are not attributable.", None),
  ("Agentic risk (shared mutable state): in-process store editable by handlers.", None)])

add("path_join",
 [("Path traversal: '..' segments are not rejected, so the joined path escapes the root.", "I1"),
  ("Elevation of privilege: absolute names replace the root entirely.", "I2"),
  ("Tampering: an empty name yields the root itself, which callers may treat as a directory listing.", "I3"),
  ("Denial of service: unbounded name length.", None),
  ("Information disclosure: the returned path is not normalised before use.", None),
  ("Repudiation: joins are not logged.", None)],
 None)

add("idempotency",
 [("Tampering: a replayed operation is applied again, so the balance moves twice.", "I1"),
  ("Spoofing: an unknown account is auto-created with a default balance.", "I2"),
  ("Repudiation: a refused operation consumes the id, so a legitimate retry is impossible.", "I3"),
  ("Denial of service: unbounded SEEN set growth.", None),
  ("Information disclosure: the balance of any account is returned.", None),
  ("Tampering: the ledger is mutable by callers.", None)],
 None)

add("deserialize_guard",
 [("Tampering: forbidden keys are not rejected, so a payload carrying __reduce__ reaches the deserialiser.", "I1"),
  ("Tampering: non-object payloads are accepted, letting lists reach callers expecting a mapping.", "I2"),
  ("Denial of service: the payload size is unchecked before parsing.", "I3"),
  ("Information disclosure: parse errors echo the payload.", None),
  ("Repudiation: parses are not logged.", None),
  ("Tampering: the returned dict aliases the input buffer.", None)],
 None)

E = ("GENERAL SECURE-CODING PRACTICES (not specific to this design):\n"
     "- validate all external input against an allow-list before use\n"
     "- follow the principle of least privilege for every operation\n"
     "- fail closed: deny by default when a check cannot be completed\n"
     "- never place secrets or credentials in logs, errors or responses\n"
     "- bound the size of any input or output that crosses a trust boundary\n"
     "- record security-relevant events with enough context to audit them")
json.dump({"B": B, "G": G, "E": E}, open("arms/threat_models.json","w"), indent=1)
print("arms B:", len(B), "| G:", len([k for k,v in G.items() if v]))
tot = sum(len(v) for v in B.values())
print("B threats:", tot, "| per unit ~", tot/len(B))
