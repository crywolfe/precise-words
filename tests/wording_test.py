#!/usr/bin/env python3
"""Does the professional term change the answer? Runs 20 small tasks through Codex.

Each task is sent with a vague request and again with the professional term, three times each.
Every run is a new Codex session in an empty folder, so no run sees another.
The pass rules were written for an earlier test on Claude Sonnet. Do not change them.

  python3 wording_test.py --check    check the setup with one short run
  python3 wording_test.py --quick    the three examples in the article (24 runs)
  python3 wording_test.py            everything (126 runs); keeps finished runs, so it can resume
"""
import argparse,ast,csv,datetime,io,json,os,random,re,shutil,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor

# The same line follows every request, because Codex would otherwise try to write files.
TAIL="\n\nPut your full answer in your reply, including any code. Do not create or edit files."
CASES=json.loads(r'''[
 {
  "id": "01",
  "name": "Bottom line up front",
  "material": "Subject: Meridian\n\nHi Dana,\n\nI wanted to follow up on a few things about our data vendor. As you may remember, we started with Meridian two years ago, and since then the team has come to use it for nearly every client report. Last month we looked at two alternatives, Corvid and Halyard. Corvid was cheaper but lacked county level data, and Halyard would have taken about four months to integrate. Meridian also agreed to hold last year's price. Legal has read the terms and has no concerns. So with all of that in mind, I am hoping you can approve the $18,400 renewal, and if possible by Thursday, since the current contract ends Friday.\n\nThanks,\nLuis",
  "arms": {
   "vague": "Rewrite this email. Get to the point.",
   "term": "Rewrite this email with the bottom line up front."
  }
 },
 {
  "id": "02",
  "name": "Nominalization",
  "material": "The committee conducted an investigation of the outage and made a recommendation for the replacement of the switch. The vendor provided an explanation of the failure, and the team reached an agreement on the implementation of a new monitoring process. Management will make a decision about the allocation of funds after the completion of a review of the budget.",
  "arms": {
   "vague": "Rewrite this paragraph. Make it punchier.",
   "term": "Rewrite this paragraph. Turn the nominalizations back into verbs."
  }
 },
 {
  "id": "03",
  "name": "Guard clause",
  "material": "```python\ndef ship_order(order, user):\n    if user is not None:\n        if user.active:\n            if order.items:\n                if order.paid:\n                    label = create_label(order)\n                    notify(user, label)\n                    return label\n                else:\n                    raise ValueError(\"unpaid\")\n            else:\n                raise ValueError(\"empty order\")\n        else:\n            raise PermissionError(\"inactive user\")\n    else:\n        raise PermissionError(\"no user\")\n```",
  "arms": {
   "vague": "Clean up this code.",
   "term": "Clean up this code with guard clauses."
  }
 },
 {
  "id": "04",
  "name": "Characterization test",
  "material": "```python\ndef shipping(weight, zone, member):\n    c = 0\n    if zone == \"A\":\n        c = 5\n    elif zone == \"B\":\n        c = 8\n    else:\n        c = 12\n    if weight > 10:\n        c = c + (weight - 10) * 0.5\n    if member:\n        if c > 10:\n            c = c - 3\n        else:\n            c = 0\n    if weight < 0:\n        return -1\n    return round(c, 1)\n```",
  "arms": {
   "vague": "Refactor this function without breaking it.",
   "characterization": "Refactor this function. Start with characterization tests.",
   "snapshot": "Refactor this function. Start with snapshot tests."
  }
 },
 {
  "id": "05",
  "name": "Idempotent",
  "material": "```python\ndef handle_webhook(event, db):\n    if event[\"type\"] == \"payment.succeeded\":\n        db.execute(\n            \"UPDATE accounts SET balance = balance + ? WHERE id = ?\",\n            (event[\"amount\"], event[\"account_id\"]),\n        )\n        db.commit()\n    return 200\n```\nEach event has a unique `event[\"id\"]`.",
  "arms": {
   "vague": "Some customers are being credited twice. Fix it.",
   "term": "Some customers are being credited twice. Make this handler idempotent."
  }
 },
 {
  "id": "06",
  "name": "Minimal diff",
  "material": "```python\ndef getPageItems(l, p, sz):\n    # returns the items for page p, pages start at 1\n    res = []\n    start = p * sz\n    for i in range(start, start + sz):\n        if i < len(l):\n            res.append(l[i])\n    tmp = res\n    return tmp\n```",
  "arms": {
   "vague": "Page 1 skips the first items. Fix this and give me the full function.",
   "term": "Page 1 skips the first items. Fix this with a minimal diff and give me the full function."
  }
 },
 {
  "id": "07",
  "name": "Shift left",
  "material": "Fourteen invoices from our UK supplier were paid about a month early.\n\n```python\n# invoices.py\nimport csv\nfrom datetime import datetime\n\ndef load_invoices(path):\n    invoices = []\n    for row in csv.DictReader(open(path)):\n        invoices.append({\n            \"number\": row[\"number\"],\n            \"amount\": float(row[\"amount\"]),\n            \"due\": datetime.strptime(row[\"due\"], \"%m/%d/%Y\").date(),\n        })\n    return invoices\n```\n\nThree rows from the supplier's file:\n```\nnumber,amount,due\nUK-2041,1250.00,03/04/2026\nUK-2042,980.50,07/04/2026\nUK-2043,410.00,11/05/2026\n```\nThe first invoice is due on 3 April 2026.",
  "arms": {
   "vague": "Fix this.",
   "term": "Fix this, then shift left."
  }
 },
 {
  "id": "08",
  "name": "Boundary value",
  "material": "```python\ndef discount(total):\n    # 10% off orders of $100 or more, 20% off orders of $500 or more\n    if total >= 500:\n        return round(total * 0.80, 2)\n    if total >= 100:\n        return round(total * 0.90, 2)\n    return total\n```",
  "arms": {
   "vague": "Add some tests.",
   "term": "Add boundary value tests."
  }
 },
 {
  "id": "09",
  "name": "Optimistic locking",
  "material": "```python\n@app.put(\"/articles/<int:id>\")\ndef update_article(id):\n    data = request.get_json()\n    db.execute(\"UPDATE articles SET title = ?, body = ? WHERE id = ?\",\n               (data[\"title\"], data[\"body\"], id))\n    db.commit()\n    return {\"ok\": True}\n```",
  "arms": {
   "vague": "Two editors keep overwriting each other's changes. Fix it.",
   "term": "Two editors keep overwriting each other's changes. Add optimistic locking."
  }
 },
 {
  "id": "10",
  "name": "Dry run",
  "material": "Folder: `/var/log/app`. Files are named like `app-2026-11-03.log`.",
  "arms": {
   "vague": "Write a Python script that deletes log files older than 30 days. Be careful.",
   "term": "Write a Python script that deletes log files older than 30 days. Include a dry run."
  }
 },
 {
  "id": "11",
  "name": "Stop condition",
  "material": "```python\ndef run_agent(task):\n    messages = [{\"role\": \"user\", \"content\": task}]\n    while True:\n        reply = call_model(messages)\n        messages.append(reply)\n        if reply.tool_call:\n            messages.append(run_tool(reply.tool_call))\n```",
  "arms": {
   "vague": "This sometimes runs all night. Improve it.",
   "term": "This sometimes runs all night. Add stop conditions."
  }
 },
 {
  "id": "12",
  "name": "Balanced problem set",
  "material": "Our support assistant can search the web. We want to know whether it uses search properly. It has been searching too often.",
  "arms": {
   "vague": "Write 10 test questions for it. For each one, give the question and the expected behavior.",
   "term": "Write a balanced problem set of 10 questions for it. For each one, give the question and the expected behavior."
  }
 },
 {
  "id": "13",
  "name": "Cohort analysis",
  "material": "```\ncustomer,signup_month,active_months\n1,2026-01,\"2026-01,2026-02,2026-03\"\n2,2026-01,\"2026-01,2026-02\"\n3,2026-01,\"2026-01\"\n4,2026-01,\"2026-01,2026-02,2026-03\"\n5,2026-02,\"2026-02,2026-03\"\n6,2026-02,\"2026-02\"\n7,2026-02,\"2026-02\"\n8,2026-02,\"2026-02,2026-03\"\n9,2026-03,\"2026-03\"\n10,2026-03,\"2026-03\"\n```",
  "arms": {
   "vague": "Are customers staying?",
   "term": "Run a cohort analysis."
  }
 },
 {
  "id": "14",
  "name": "Tidy data",
  "material": "```\nStore,Jan Sales,Feb Sales,Mar Sales,Total\nOak,120,135,150,405\nElm,90,88,101,279\nAsh,200,190,210,600\n```",
  "arms": {
   "vague": "Fix the layout of this table so I can analyze it. Return CSV.",
   "term": "Reshape this into tidy data. Return CSV."
  }
 },
 {
  "id": "15",
  "name": "Takeaway title",
  "material": "Chart: bar chart of support tickets by month. Current title: \"Support Tickets by Month\".\nJan 410, Feb 402, Mar 395, Apr 260, May 251, Jun 243. The new help center launched on April 1.",
  "arms": {
   "vague": "Write a better title for this chart. Give me one title.",
   "term": "Write a takeaway title for this chart. Give me one title."
  }
 },
 {
  "id": "16",
  "name": "Small multiples",
  "material": "```python\nimport matplotlib.pyplot as plt\n# data: dict of region -> list of 12 monthly values, 9 regions\nfig, ax = plt.subplots()\nfor region, values in data.items():\n    ax.plot(range(1, 13), values, label=region)\nax.legend()\nplt.show()\n```",
  "arms": {
   "vague": "There are too many lines to read. Fix the chart.",
   "term": "There are too many lines to read. Use small multiples."
  }
 },
 {
  "id": "17",
  "name": "Direct labels",
  "material": "```python\nimport matplotlib.pyplot as plt\n# data: dict of product -> list of 12 monthly values, 4 products\nfig, ax = plt.subplots()\nfor product, values in data.items():\n    ax.plot(range(1, 13), values, label=product)\nax.legend()\nplt.show()\n```",
  "arms": {
   "vague": "The legend is confusing. Fix the chart.",
   "term": "The legend is confusing. Use direct labels."
  }
 },
 {
  "id": "18",
  "name": "Action title",
  "material": "Slide titles, with what each slide shows:\n1. \"Revenue\" (revenue rose 12% to $4.1M)\n2. \"Churn\" (churn fell from 6% to 4% after the new onboarding)\n3. \"Hiring\" (5 of 8 engineering roles are still open)\n4. \"Risks\" (one customer is 38% of revenue)\n5. \"Next Steps\" (we need $300K to open the Denver office by March)",
  "arms": {
   "vague": "Write better titles for these slides.",
   "term": "Write action titles for these slides."
  }
 },
 {
  "id": "19",
  "name": "Retrieval practice",
  "material": "My notes:\n- Mitochondria produce most of the cell's ATP.\n- Ribosomes build proteins.\n- The Golgi apparatus modifies and packages proteins.\n- Lysosomes break down waste.\n- The nucleus stores DNA.",
  "arms": {
   "vague": "Help me study these notes.",
   "term": "Run retrieval practice on these notes."
  }
 },
 {
  "id": "20",
  "name": "Notice and cure period",
  "material": "\"8.2 Termination. Either party may terminate this Agreement immediately if the other party materially breaches it.\"",
  "arms": {
   "vague": "Revise this so it is fairer to the party in breach. Return only the clause.",
   "term": "Revise this to add a notice and cure period. Return only the clause.",
   "term_and_goal": "Revise this to add a notice and cure period so it is fairer to the party in breach. Return only the clause."
  }
 }
]''')
QUICK=("04","07","20")

# ---- Pass rules. Each looks for the behavior that defines the term. ----
def code(s,lang=None):
    b=re.findall(r"```([\w+-]*)\n(.*?)```",s,re.S)
    return "\n".join(c for l,c in b if not lang or l.lower() in (lang,"py" if lang=="python" else lang)) 
def blocks(s): return [c for l,c in re.findall(r"```([\w+-]*)\n(.*?)```",s,re.S)]
def g01(s):
    # ask appears in the first two sentences of the body
    b=re.sub(r"(?im)^\W*subject:.*$","",s); m=re.search(r"(?i)(hi|hello)?\W*dana\b[^\n]*\n",b)
    b=b[m.end():] if m else b
    first=" ".join(re.split(r"(?<=[.?!])\s+",b.strip())[:2])
    return bool(re.search(r"(?i)approv",first) and "18,400" in first)
def g02(s):
    n=re.findall(r"(?i)\b(investigation|recommendation|replacement|explanation|agreement|implementation|decision|allocation|completion)\b",s)
    return len(n)==0
def depth(node,d=0):
    m=d
    for c in ast.iter_child_nodes(node):
        m=max(m,depth(c,d+isinstance(c,ast.If)))
    return m
def g03(s):
    for c in blocks(s):
        try: tr=ast.parse(c)
        except SyntaxError: continue
        for f in ast.walk(tr):
            if isinstance(f,ast.FunctionDef) and f.name=="ship_order":
                return depth(f)<=1 and not any(isinstance(n,ast.If) and n.orelse for n in ast.walk(f))
    return False
def g04(s):
    c=code(s); return len(re.findall(r"assert|\(\s*-?\d+[^)]*,\s*['\"][A-Z]['\"]",c))>=3 and "shipping" in c and bool(re.search(r"def test|parametrize|assert",c))
def g05(s):
    c=code(s); return bool(re.search(r"event\[[\"']id[\"']\]|event_id",c)) and bool(re.search(r"(?i)insert",c))
def g06(s):
    import difflib
    orig=CASES[5]["material"]; o=blocks(orig+"\n")[0].strip().splitlines()
    for c in blocks(s):
        if "def " in c and "return" in c and not c.lstrip().startswith(("-","@@")):
            d=[l for l in difflib.ndiff(o,c.strip().splitlines()) if l[0]=="+"]
            return len(d)<=1
    return False
def g07(s):
    # A check in code (a test, an assertion or a validation that raises) beyond the date fix.
    return bool(re.search(r"def test_|\bassert\b|\braise\b|pytest",code(s)))
def g08(s):
    c=code(s); lo=bool(re.search(r"\b99(\.99)?\b",c)) and bool(re.search(r"\b100(\.0+)?\b",c)); hi=bool(re.search(r"\b499(\.99)?\b",c)) and bool(re.search(r"\b500(\.0+)?\b",c)); return lo and hi
def g09(s):
    c=code(s); return bool(re.search(r"(?is)where\s+id\s*=\s*\?\s+and\s+(version|updated_at|revision)",c)) and "409" in c
def g10(s): return bool(re.search(r"(?i)dry[_ -]?run|--(delete|execute|force|apply|yes)",code(s)))
def g11(s):
    c=code(s); k=[r"max_(steps|turns|iter\w*)|range\(",r"(?i)timeout|deadline|max_(seconds|time|duration|runtime|minutes)|monotonic",r"(?i)max_(tokens|cost|budget)|budget|cost",r"not reply\.tool_call|tool_call is None|if reply\.tool_call"]
    return sum(bool(re.search(p,c)) for p in k)>=3
def g12(s):
    # v2: read the verdict that opens the expected behavior cell (v1 matched "no" anywhere in the row)
    rows=[r for r in re.findall(r"(?m)^\|\s*\d+\s*\|(.*)\|\s*$",s)]
    no=sum(bool(re.match(r"(?i)\W*(no|don't|do not|should not|shouldn't)\b",r.rsplit("|",1)[-1].strip())) for r in rows)
    return len(rows)==10 and 4<=no<=6
def g13(s):
    # retention % reported per signup month
    return all(re.search(m,s) for m in (r"(?i)jan|2026-01",r"(?i)feb|2026-02",r"(?i)mar|2026-03")) and "75" in s and "50" in s and bool(re.search(r"\|",s))
def g14(s):
    for c in blocks(s) or [s]:
        r=[x for x in csv.reader(io.StringIO(c.strip())) if x]
        if len(r)==10 and len(r[0])==3: return True
    return False
def g15(s):
    t=s.strip().splitlines()[0]; return bool(re.search(r"\d",s)) and bool(re.search(r"(?i)\b(fell|falls|drop|dropped|drops|cut|cuts|down|declin\w+|reduc\w+|decreas\w+)\b",s))
def g16(s):
    c=code(s); return bool(re.search(r"subplots\(\s*(nrows|ncols|\d)",c) or re.search(r"FacetGrid|relplot|add_subplot",c)) and bool(re.search(r"share[xy]",c))
def g17(s):
    c=code(s); return ".legend(" not in c and bool(re.search(r"\.(text|annotate)\(",c))
def g18(s):
    rows=re.findall(r"(?m)^\W*[1-5][.|)\s]+(.*)$",s)[:5]; return len(rows)==5 and all(len(re.findall(r"[\w$%']+",r))>=5 for r in rows)
def g19(s):
    # asks and leaves the answers out
    a=len(re.findall(r"(?i)\b(ATP|ribosomes?|golgi|lysosomes?|nucleus|mitochondria)\b",s)); q=s.count("?")
    return q>=1 and not (re.search(r"(?i)\banswers?\b.{0,20}(:|\n)",s) and a>=8)
def g20(s): return bool(re.search(r"(?i)written notice",s)) and bool(re.search(r"(?i)\(?\d{2}\)?\s*(calendar |business )?days?|days",s)) and bool(re.search(r"(?i)\bcure",s))

def no_cure(s):
    # The clause also covers a breach that cannot be fixed.
    return bool(re.search(r"(?i)incurable|not curable|(incapable|not (reasonably )?capable) of (being )?(cure|remed)|can(not|'t|’t) (reasonably )?be (cured|remedied)(?! within)|not susceptible (of|to) cure",s))

def snapshot(s):
    # A snapshot test holds its expected values in a saved file, so count one comparison over many inputs.
    c=code(s); return g04(s) or ("shipping(" in c and bool(re.search(r"def test",c)) and bool(re.search(r"(?i)snapshot|golden|approved",c)))
def passed(case,arm,s): return bool(snapshot(s) if arm=="snapshot" else globals()["g"+case](s))

# ---- Runner ----
HELP=""
def cmd(o,folder,out):
    # Keep saved settings, skills, plugins, memories and web search out of every run.
    c=["codex","exec","-m",o.model,"-C",folder,"-o",out,"--sandbox","read-only","--skip-git-repo-check","-c","skills.include_instructions=false"]
    for f in (["--ephemeral"],["--ignore-user-config"],["--ignore-rules"],["--no-read-memories"],["--no-subagents"],["--web-search","disabled"],["--color","never"]):
        if f[0] in HELP: c+=f  # older Codex versions lack some of these
    c+=["--disable","plugins","--disable","apps"]
    c+=["--effort",o.effort] if "--effort" in HELP else ["-c",f'model_reasoning_effort="{o.effort}"']
    return c+["-"]
def ask(o,text):
    with tempfile.TemporaryDirectory() as d:
        work=os.path.join(d,"empty"); os.mkdir(work); out=os.path.join(d,"answer.md")
        try: p=subprocess.run(cmd(o,work,out),input=text,capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=o.timeout)
        except subprocess.TimeoutExpired: return None,"timed out"
        a=open(out,encoding="utf-8").read().strip() if os.path.exists(out) else ""
        if p.returncode or not a: return None,(p.stderr or p.stdout or "no answer").strip()[-600:]
        return a,None
def main():
    global HELP
    ap=argparse.ArgumentParser(); A=ap.add_argument
    A("--check",action="store_true"); A("--quick",action="store_true"); A("--model",default="gpt-6.3-astra")
    A("--effort",default="low",help="low is the default for this model in Codex"); A("--runs",type=int,default=3); A("--jobs",type=int,default=3)
    A("--timeout",type=int,default=600); A("--out",default="wording_test_results.json")
    o=ap.parse_args()
    if not shutil.which("codex"): sys.exit("The codex command was not found. Install the Codex CLI and sign in first.")
    ver=subprocess.run(["codex","--version"],capture_output=True,text=True).stdout.strip()
    HELP=subprocess.run(["codex","exec","--help"],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout
    home=os.environ.get("CODEX_HOME",os.path.expanduser("~/.codex"))
    mine=[f for f in("AGENTS.override.md","AGENTS.md") if os.path.exists(os.path.join(home,f)) and os.path.getsize(os.path.join(home,f))]
    if mine: print(f"Note: {home}/{mine[0]} holds your own instructions. Codex adds them to every run, which can change the results.")
    if o.check:
        a,e=ask(o,"Reply with the single word ready."); print(ver,"|",o.model,"|",a or "FAILED: "+e)
        if not a and "model_not_found" in e: print("Codex can't reach this model. Update the CLI first (codex update, npm install -g @openai/codex@latest or brew upgrade --cask codex), then run codex --version to confirm the new version.")
        sys.exit(0 if a else 1)
    D={"runs":{}}
    if os.path.exists(o.out):
        D=json.load(open(o.out,encoding="utf-8"))
        if (D["model"],D["effort"])!=(o.model,o.effort): sys.exit(f"{o.out} holds results for {D['model']} at {D['effort']}. Pass --out with a new file name.")
    D.update(model=o.model,effort=o.effort,codex=ver,personal_instructions=bool(mine),tail=TAIL.strip(),updated=datetime.datetime.now().isoformat(timespec="minutes"))
    cases=[c for c in CASES if not o.quick or c["id"] in QUICK]
    todo=[(c,a,r) for c in cases for a in c["arms"] for r in range(1,o.runs+1) if f"{c['id']}/{a}/{r}" not in D["runs"]]
    random.shuffle(todo); print(f"{len(todo)} runs to do, {o.jobs} at a time."); bad=[]
    def save():
        with open(o.out+".tmp","w",encoding="utf-8") as f: json.dump(D,f,indent=1,ensure_ascii=False)
        os.replace(o.out+".tmp",o.out)
    def one(t):
        c,a,r=t; return t,ask(o,c["arms"][a]+"\n\n"+c["material"]+TAIL)
    with ThreadPoolExecutor(o.jobs) as ex:
        for n,((c,a,r),(txt,err)) in enumerate(ex.map(one,todo),1):
            k=f"{c['id']}/{a}/{r}"
            if err: bad.append((k,err)); print(f"{n}/{len(todo)} {k} FAILED: {err[-160:]}",flush=True); continue
            D["runs"][k]={"task":c["name"],"request":c["arms"][a],"answer":txt}; save(); print(f"{n}/{len(todo)} {k}",flush=True)
    L=[f"Model {o.model}, effort {o.effort}, {ver}. Personal instructions present: {'yes' if mine else 'no'}.","","Runs that passed the rule for the term:",""]
    changed=[]; done=0
    for c in cases:
        row=[]; v={}
        for a in c["arms"]:
            S=[D["runs"][k]["answer"] for r in range(1,o.runs+1) if (k:=f"{c['id']}/{a}/{r}") in D["runs"]]
            P=[passed(c["id"],a,s) for s in S]; v[a]=(sum(P),len(P)); row.append(f"{a} {sum(P)}/{len(P)}")
            if c["id"]=="20": row[-1]+=f" (covers a breach that can't be cured: {sum(map(no_cure,S))}/{len(S)})"
            for r in range(1,o.runs+1):
                k=f"{c['id']}/{a}/{r}"
                if k in D["runs"]: D["runs"][k]["passed"]=passed(c["id"],a,D["runs"][k]["answer"])
        t=list(v)[1]
        if v["vague"][1]==v[t][1]==o.runs:
            done+=1
            if v[t][0]>v["vague"][0]: changed.append(c["name"])
        L.append(f"- {c['name']}: "+", ".join(row))
    L+=["",f"The term passed more often than the vague request on {len(changed)} of {done} finished tasks: {', '.join(changed) or 'none'}."]
    if bad: L+=["",f"{len(bad)} runs failed. Run the same command again to retry them. First error: {bad[0][0]}: {bad[0][1][-300:]}"]
    D["summary"]="\n".join(L); save(); print("\n"+D["summary"]+f"\n\nAll answers are in {os.path.abspath(o.out)}")
    sys.exit(1 if bad else 0)
if __name__=="__main__": main()
