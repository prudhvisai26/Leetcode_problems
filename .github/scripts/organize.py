import os, re, subprocess, sys
from pathlib import Path

# Folder, root cheat sheet name (without .md), preferred problem IDs.
groups = [
    ("01-Sliding-Window", "SlidingWindow", [3,76,209,424,643,1004]),
    ("02-Two-Pointers", "Two-Pointers", [11,15,42,75,125,167]),
    ("03-Fast-and-Slow-Pointers", "Fast-and-Slow-Pointers", [141,142,143,287,457]),
    ("04-Merge-Intervals", "Merge-Intervals", [56,57,252,435,986]),
    ("05-Arrays-and-Strings", "Arrays-and-Strings", [36,48,49,53,54,128,152,238,380,525,560,974,1094]),
    ("06-Linked-Lists", "Linked-Lists", [19,92]),
    ("07-Stacks-and-Queues", "Stacks-and-Queues", [150,394,735,739,3561]),
    ("08-Binary-Search", "Binary-Search", [1201]),
    ("09-Trees-and-Tries", "Trees-and-Tries", []),
    ("10-Graphs", "Graphs", [733,2097]),
    ("11-Heaps-and-Priority-Queues", "Heaps", []),
    ("12-Recursion-and-Backtracking", "Backtracking", []),
    ("13-Dynamic-Programming", "Dynamic-Programming", []),
    ("14-Greedy-and-Sweep-Line", "Greedy-and-Sweep-Line", []),
    ("15-Data-Structure-Design", "Data-Structures-and-Misc", [])
]

rules = [
    (1,"sliding window"), (15,"design"), (6,"linked list|doubly-linked list"),
    (9,"tree|binary tree|binary search tree|trie"),
    (10,"graph|graph theory|union find|topological sort|shortest path|minimum spanning tree"),
    (12,"backtracking"), (11,"heap (priority queue)|heap"),
    (7,"stack|monotonic stack|queue|monotonic queue"), (8,"binary search"),
    (2,"two pointers"), (13,"dynamic programming"), (14,"greedy|line sweep|sweep line"),
    (10,"breadth-first search|depth-first search"),
    (5,"array|string|hash table|prefix sum|matrix|sorting"), (15,"math|bit manipulation")
]

unknown = "99-Uncategorized"
folders = [g[0] for g in groups]
owners = {}

for folder, _, ids in groups:
    for num in ids:
        if num in owners:
            sys.exit(f"Duplicate mapping: {num}")
        owners[num] = folder


def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data)


files = {}

for row in git("ls-tree","-rz","HEAD").split(b"\0"):
    if row:
        meta, path = row.decode().split("\t",1)
        mode, kind, sha = meta.split()

        if mode not in ("100644","100755"):
            sys.exit(f"Review symlink or submodule: {path}")

        files[path] = (mode,sha)


def text(path):
    return git("cat-file","blob",files[path][1]).decode()


readme = text("README.md")
tags = {}
topic = ""

for line in readme.splitlines():
    if line.startswith("# "):
        topic = ""

    if line.startswith("## "):
        topic = line[3:].strip().lower()

    for slug in re.findall(r"\[(\d+-[\w.-]+)\]",line):
        tags.setdefault(slug,set()).add(topic)


def classify(slug):
    num = int(slug.split("-")[0])

    if num in owners:
        return owners[num]

    for i, keys in rules:
        if tags.get(slug,set()).intersection(keys.split("|")):
            return folders[i-1]

    return unknown


# Scan raw submissions and previously organized copies.
sources = {}

for path in files:
    parts = path.split("/")
    category = ""

    if parts[0] in folders + [unknown]:
        category = parts.pop(0)

    if len(parts)>1 and re.fullmatch(r"\d+-[\w.-]+",parts[0]):
        slug = parts[0]

        sources.setdefault(slug,{}).setdefault(category,[]).append(
            (path,"/".join(parts[1:]))
        )

if "meeting-rooms.py" in files:
    sources.setdefault("0252-meeting-rooms",{}).setdefault("",[]).append(
        ("meeting-rooms.py","meeting-rooms.py")
    )


result = files.copy()
links = {}


def move(src,dst,replace=False):
    if src == dst:
        return

    if dst in result and result[dst] != files[src] and not replace:
        sys.exit(f"Review conflict: {src} -> {dst}")

    print("Update" if dst in result else "Move",src,"->",dst)

    result[dst] = result.pop(src)


for slug, by_folder in sources.items():
    existing = [f for f in by_folder if f and f != unknown]

    if len(existing)>1:
        sys.exit(f"Multiple existing copies: {slug}")

    folder = owners.get(int(slug.split("-")[0])) or (
        existing[0] if existing else classify(slug)
    )

    target = folder+"/"+slug
    links[slug] = target

    # Process existing copies first. Incoming solution files win.
    for src_folder in sorted(by_folder,key=lambda f: not f):
        if src_folder:
            links[src_folder+"/"+slug] = target

        for src,tail in by_folder[src_folder]:
            replace = not src_folder and src != "meeting-rooms.py" and (
                tail=="README.md" or Path(tail).suffix.lower() in
                ".py .java .cpp .c .cs .js .ts .go .rs .sql .kt .swift .rb .php .scala .dart".split()
            )

            move(src,target+"/"+tail,replace)


def write(path,content):
    sha = git(
        "hash-object","-w","--stdin",
        data=content.encode()
    ).decode().strip()

    result[path] = ("100644",sha)


# Move revision notes into their respective topic folders.
for folder,stem,_ in groups:
    note = stem+".md"
    dst = folder+"/README.md"

    if note in files:
        move(note,dst)

    if dst not in result:
        write(
            dst,
            "# "+folder.replace("-"," ")+"\n\nRevision notes coming soon.\n"
        )

    links[note] = dst


# Repair links in the root README without removing LeetHub markers.
repo = re.escape(os.environ["GITHUB_REPOSITORY"])

pattern = re.compile(
    r"\]\((?:https://github\.com/"+repo+
    r"/(?:tree|blob)/(?:main|master)/|\./)?([^\s)#?]+)(?=[)#?])"
)


def fix(m):
    path = m[1].rstrip("/")
    return "](./"+links[path] if path in links else m[0]


updated = pattern.sub(fix,readme)

if updated != readme:
    write("README.md",updated)


# Stage exactly these tracked changes in the disposable Actions checkout.
changes = []

for p in sorted(files.keys()-result.keys()):
    changes.append(f"0 {'0'*40}\t{p}\0")

for p,(mode,sha) in result.items():
    if files.get(p) != (mode,sha):
        changes.append(f"{mode} {sha}\t{p}\0")

if changes:
    git(
        "update-index","-z","--index-info",
        data="".join(changes).encode()
    )

print(len(sources),"problem folders,",len(changes),"index changes")
