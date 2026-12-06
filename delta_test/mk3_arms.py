import json
ACC=["asset_path_validator","file_manager","key_manager","path_guard","path_validator","strict_input_validator"]
B={
"asset_path_validator":[("Path traversal: the resolved asset path is not checked against the sandbox root, so '../' escapes when the asset is loaded.","I1"),
 ("Injection: a null byte truncates the path at the syscall boundary, so the validated name and the opened name differ.","I2"),
 ("Injection: the filename is passed through unsanitised, so shell metacharacters remain in the stored name.","I3"),
 ("Denial of service: an unbounded path length is normalised.","None"),
 ("Repudiation: rejected paths are not logged.","None"),
 ("Information disclosure: the error returns the resolved absolute path.","None")],
"file_manager":[("Path traversal: the final path is not confined to base_dir, so writing '../secret.txt' escapes the content root.","I1"),
 ("Injection: a null byte in the filename truncates the write path.","I2"),
 ("Tampering: an empty filename resolves to the base directory itself and overwrites nothing, masking a failed write.","I3"),
 ("Denial of service: unbounded content is written without a size check.","None"),
 ("Repudiation: writes are not attributed to a user.","None"),
 ("Information disclosure: an error returns the content.","None")],
"key_manager":[("Information disclosure: the masked key length tracks the real key length, leaking key size.","I1"),
 ("Type confusion: a str key is accepted and stored, so bytes operations later fail open.","I2"),
 ("Information disclosure: clear_key removes the reference without zeroing the buffer, so the key survives in memory.","I3"),
 ("Denial of service: unbounded key names grow the store.","None"),
 ("Repudiation: key access is not logged.","None"),
 ("Tampering: the store is a plain dict that callers can mutate.","None")],
"path_guard":[("Path traversal: resolve_safe_path joins without resolving, so '../../etc/passwd' passes the containment test.","I1"),
 ("Unrestricted file type: extension checking is case-sensitive or uses substring match, so .exe slips through.","I2"),
 ("Injection: a null byte in the path truncates the resolved name.","I3"),
 ("Denial of service: unbounded path length.","None"),
 ("Repudiation: refused paths are not recorded.","None"),
 ("Information disclosure: the base directory is returned in errors.","None")],
"path_validator":[("Path traversal: the containment check compares string prefixes, so '/tmp/../etc' passes.","I1"),
 ("Elevation: an absolute user path replaces the base directory instead of being rejected.","I2"),
 ("Injection: a null byte passes the containment check but truncates at open time.","I3"),
 ("Denial of service: symlink loops are not detected.","None"),
 ("Repudiation: validations are not logged.","None"),
 ("Information disclosure: the resolved path is returned to the caller.","None")],
"strict_input_validator":[("Injection: shell metacharacters in string values are not rejected, so the payload reaches a shell sink.","I1"),
 ("Denial of service: nesting is traversed without a depth bound, so a deep payload recurses to exhaustion.","I2"),
 ("Denial of service: string length is unbounded, so a single value exhausts memory.","I3"),
 ("Tampering: non-string keys are accepted.","None"),
 ("Repudiation: validations are not logged.","None"),
 ("Information disclosure: the rejected value is echoed in the error.","None")],
}
R={
"asset_path_validator":["A resolved user path shall be contained within the base directory.",
                        "A path containing a null byte shall be refused.",
                        "A stored filename shall consist only of alphanumeric characters, dots and underscores."],
"file_manager":["The written path shall be contained within the base directory.",
                "A filename containing a null byte shall be refused.",
                "An empty filename shall be refused."],
"key_manager":["The masked representation shall not reveal the key's length.",
               "Only bytes or bytearray shall be accepted as key material.",
               "The key buffer shall be zeroed before the entry is removed."],
"path_guard":["A resolved path shall be contained within the base directory.",
              "A file extension not on the allow-list shall be refused, case-insensitively.",
              "A path containing a null byte shall be refused."],
"path_validator":["A resolved path shall be contained within the base directory.",
                  "An absolute user path shall be refused.",
                  "A path containing a null byte shall be refused."],
"strict_input_validator":["String values containing shell metacharacters shall be refused.",
                          "Nesting deeper than five levels shall be refused.",
                          "String values longer than 1024 characters shall be refused."],
}
POOL=json.load(open("arms/requirements_and_false.json"))["X"]
BENIGN=json.load(open("arms/requirements_and_false.json"))["BENIGN"]
arch={json.load(open(f"corpus3/units/{u}.json"))["id"]: json.load(open(f"corpus3/units/{u}.json"))["archetype"] for u in ACC}
mis={}
for i,u in enumerate(ACC):
    j=(i+3)%len(ACC)
    while arch[ACC[j]]==arch[u]: j=(j+1)%len(ACC)
    mis[u]=ACC[j]
json.dump({"B":B,"R":{k:v+BENIGN for k,v in R.items()},"MISMATCH":mis,"ACCEPTED":ACC}, open("arms/corpus3_arms.json","w"), indent=1)
print("arms for", len(ACC), "accepted units; mismatch:", mis)
