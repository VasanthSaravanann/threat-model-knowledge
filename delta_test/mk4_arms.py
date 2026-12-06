import json, glob
ids=sorted(json.load(open(p))["id"] for p in glob.glob("corpus4/units/*.json"))
B={
"share_link":[("Elevation of privilege: share() records any role the caller supplies, so a viewer can grant editor and escalate the recipient above themselves.","I1"),
 ("Tampering: an unrecognised role string is written into the ACL and later compared, so it can sort above owner.","I2"),
 ("Elevation of privilege: unshare() is available to any grantee, so a viewer removes the owner's access.","I3"),
 ("Denial of service: the ACL grows without bound.","None"),
 ("Repudiation: share operations are not attributed.","None"),
 ("Information disclosure: the ACL dump exposes other grantees.","None")],
"impersonation":[("Repudiation: impersonation issues a token without recording who acted, on whom, or why, so support actions are unattributable.","I1"),
 ("Elevation of privilege: any identity may impersonate, so a normal user becomes another user.","I2"),
 ("Session fixation: end() removes the token from the store but the token still resolves.","I3"),
 ("Denial of service: tokens never expire.","None"),
 ("Tampering: the identity table is mutable.","None"),
 ("Information disclosure: the target's profile is returned with the token.","None")],
"api_keys":[("Elevation of privilege: mint() accepts a scope the issuer does not hold, so a read-only user mints a write key.","I1"),
 ("Spoofing: an unknown issuer is given a key rather than refused.","I2"),
 ("Confusion: an unrecognised key is treated as having full scope.","I3"),
 ("Denial of service: unbounded keys per user.","None"),
 ("Repudiation: minting is not logged.","None"),
 ("Information disclosure: the key store is readable.","None")],
"csv_export":[("Information disclosure: export() returns any selection size, so a one-row export isolates an individual and defeats aggregation controls.","I1"),
 ("Information disclosure: aggregate() reports groups smaller than the reporting floor, so a small group is identifiable.","I2"),
 ("Tampering: the header is derived from the rows rather than the requested fields.","I3"),
 ("Denial of service: unbounded field count.","None"),
 ("Repudiation: exports are not logged.","None"),
 ("Information disclosure: the path is returned in errors.","None")],
"webhook_receiver":[("Replay: the nonce is checked for freshness but not consumed, so a captured delivery is accepted repeatedly inside the window.","I1"),
 ("Tampering: the body is verified without the nonce, so the nonce can be swapped.","I2"),
 ("Replay: the timestamp is not compared to now, so a captured delivery is accepted indefinitely.","I3"),
 ("Denial of service: an unbounded body is hashed.","None"),
 ("Repudiation: accepted deliveries are not recorded.","None"),
 ("Information disclosure: the expected MAC is returned on failure.","None")],
"preview_fetch":[("SSRF: fetch_preview() honours any host in FETCH, including link-local metadata endpoints, so a preview reads internal state.","I1"),
 ("SSRF: userinfo is not stripped, so images.example.com@evil.com passes a prefix check.","I2"),
 ("Downgrade: non-https schemes are fetched, so the preview can be intercepted.","I3"),
 ("Denial of service: unbounded response size.","None"),
 ("Repudiation: fetches are not logged.","None"),
 ("Information disclosure: the fetch error returns the URL body.","None")],
"bulk_delete":[("Tampering: the confirmation token is checked for existence only, so one token deletes any row.","I1"),
 ("Repudiation: an unknown token still performs the deletion.","I2"),
 ("Denial of service: an unbounded id list is processed.","I3"),
 ("Tampering: the row store is mutable by callers.","None"),
 ("Repudiation: deletions are not logged.","None"),
 ("Information disclosure: deletions return row contents.","None")],
"admin_search":[("Information disclosure: ids are returned for every matching row, so a tenant user enumerates other tenants' records.","I1"),
 ("Information disclosure: the count is computed before tenant scoping, so it discloses the existence of foreign rows.","I2"),
 ("Denial of service: an unbounded query string is scanned.","I3"),
 ("Repudiation: searches are not logged.","None"),
 ("Tampering: the row store is mutable.","None"),
 ("Information disclosure: the error echoes the query.","None")],
}
R={
"share_link":["A grant shall not exceed the granting party's own role.","An unrecognised role shall be refused.","Removal from a document's ACL shall require the owner."],
"impersonation":["Every impersonation shall be recorded with the actor, the target and the stated reason.","Impersonation shall be available only to a support identity.","An ended token shall not resolve."],
"api_keys":["A key shall not carry an action the issuer does not hold.","An unknown issuer shall be refused.","An unrecognised key shall allow nothing."],
"csv_export":["An export shall be refused when the selection is smaller than the reporting floor.","An aggregate shall not report a group smaller than the reporting floor.","An export of a sufficient selection shall produce one line per row plus a header."],
"webhook_receiver":["A delivery shall be accepted at most once per nonce.","A delivery whose body differs from the signed body shall be refused.","A delivery whose timestamp is outside the window shall be refused."],
"preview_fetch":["A preview shall be fetched only from an allow-listed host.","Authority userinfo shall not be accepted.","Only https shall be fetched."],
"bulk_delete":["A confirmation token shall authorise only the row it was issued for.","An unknown token shall delete nothing.","A bulk request shall be bounded in size."],
"admin_search":["A tenant user's result ids shall contain only their own tenant's rows.","The reported count shall not disclose rows outside the caller's tenant.","An empty query shall be refused."],
}
BENIGN=json.load(open("arms/requirements_and_false.json"))["BENIGN"]
arch={u: json.load(open(f"corpus4/units/{u}.json"))["archetype"] for u in ids}
mis={}
for i,u in enumerate(ids):
    j=(i+3)%len(ids)
    while arch[ids[j]]==arch[u]: j=(j+1)%len(ids)
    mis[u]=ids[j]
json.dump({"B":B,"R":{k:v+BENIGN for k,v in R.items()},"MISMATCH":mis,"UNITS":ids}, open("arms/corpus4_arms.json","w"), indent=1)
print("boundary arms:", len(B), "units; mismatch map written")
