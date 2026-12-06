import json
R={
"csv_import":["The module shall neutralise any cell beginning with =, +, - or @.",
              "The module shall refuse an import larger than the documented limit.",
              "The module shall refuse a row with more fields than the documented maximum."],
"image_dims":["The module shall refuse dimensions whose product exceeds the pixel budget.",
              "The module shall reject non-integer dimensions.",
              "The module shall reject zero or negative dimensions."],
"oauth_state":["The module shall accept a state value at most once.",
               "The module shall refuse a state it did not issue.",
               "The module shall not retain the authorization code in module state."],
"flag_scope":["The module shall return a flag only for the tenant that owns it.",
              "The module shall refuse an unknown tenant.",
              "The module shall match flag names exactly, not by prefix."],
"audit_chain":["The module shall detect an edited log entry.",
               "The module shall detect truncation of the log.",
               "The module shall return sequential indices from append."],
"repo_scope":["The module shall never return a row belonging to another tenant.",
              "The module shall refuse an empty or unknown tenant.",
              "The module shall treat the query as data, never as syntax."],
"perm_set":["The module shall refuse a world-writable mode.",
            "The module shall refuse setuid and setgid bits.",
            "The module shall refuse bits outside the permission mask."],
"restore_guard":["The module shall refuse an unsigned archive.",
                 "The module shall refuse a table outside the allow-list.",
                 "The module shall permit restore only to a privileged actor."],
"shell_schedule":["The module shall refuse shell metacharacters.",
                  "The module shall require exactly five fields.",
                  "The module shall refuse subshell syntax."],
"cookie_attrs":["The session cookie shall be HttpOnly.",
                "The session cookie shall be Secure with SameSite=Strict.",
                "The module shall refuse an empty session id."],
}
DISTRACT=["Denial of service: unbounded input lengths are accepted.",
          "Repudiation: the operation is not recorded with the calling identity.",
          "Information disclosure: error messages echo the request payload."]
B={}
for uid,reqs in R.items():
    cov=[("Mechanism: " + r[0].lower() + r[1:], f"I{i+1}") for i,r in enumerate(reqs)]
    B[uid]=cov+[(d, None) for d in DISTRACT]
BENIGN=json.load(open("arms/requirements_and_false.json"))["BENIGN"]
json.dump({"B":B,"R":{k:v+BENIGN for k,v in R.items()},"UNITS":sorted(R)}, open("arms/corpus5_arms.json","w"), indent=1)
print("corpus5 arms:", len(B), "units,", sum(len(v) for v in B.values()), "threat lines")
