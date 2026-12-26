"""Showing pages to the owner in their own browser.

start() writes an index page, in the brand when there is one, into <project>/.petals-review/, kept
out of commits through git's info/exclude, and serves the project on a free
port of this machine from a detached server, so a harness time limit cannot end
it mid-review. stop() ends the server and puts the folder in the trash. A server
nobody stops ends by itself: when its review folder is gone, or when nobody has
asked it for a page for IDLE seconds.
"""
import html
import json
import os
import signal
import socket
import subprocess
import sys
import time

from . import files, git, project

FOLDER = ".petals-review"
IDLE = 12 * 60 * 60  # awake seconds: pages shown in the evening are still there in the morning
LOOK = 60  # how often, in seconds, the server looks whether it should end

_INDEX = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Review: {project}</title>
{links}  <style>
    html {{ font-synthesis: none; }}
    body {{ margin: 0; background: {bg}; color: {text}; font-family: {body}; line-height: 1.6; }}
    main {{ max-width: 960px; margin: 0 auto; padding: 48px 24px; }}
    h1 {{ font-family: {heading}; font-weight: 400; font-size: 2.4rem; line-height: 1.12; margin: 0 0 8px; }}
    .lede {{ color: {soft}; margin: 0 0 32px; }}
    ol {{ list-style: none; padding: 0; margin: 0; }}
    li {{ border-top: 1px solid {border}; padding: 16px 0; }}
    a {{ color: {primary}; font-weight: 600; }}
    .note {{ color: {soft}; margin: 4px 0 0; }}
    footer {{ margin-top: 32px; color: {soft}; }}
    code {{ font-family: {code}; }}
  </style>
</head>
<body>
  <main>
    <h1>Pages to look at</h1>
    <p class="lede">{project}. Open each page here; what to look for is under it.</p>
    <ol>
{items}
    </ol>
    <footer>When you are done, run <code>petals review --stop</code>.</footer>
  </main>
</body>
</html>
"""


# Python's own server lets five requests wait and cuts off the rest, so on a
# busy machine a page would lose pictures.
_SERVER = """import functools, http.server, os, sys, time
port, root, folder, idle, look = int(sys.argv[1]), sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 128
    asked = time.monotonic() + 60  # the first request may be slow to come
    def process_request(self, request, client_address):
        self.asked = time.monotonic()
        super().process_request(request, client_address)
    def service_actions(self):
        if time.monotonic() - self.asked > idle or not os.path.isdir(folder):
            sys.exit()
Server(("127.0.0.1", port), functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)).serve_forever(min(look, idle))
"""


# What the index wears in a project that has no brand yet: the browser's own.
_PLAIN = {"links": "  <style>:root { color-scheme: light dark; }</style>\n", "bg": "Canvas", "text": "CanvasText", "soft": "CanvasText", "border": "GrayText",
          "primary": "LinkText", "body": "system-ui, sans-serif", "heading": "system-ui, sans-serif", "code": "ui-monospace, monospace"}


def index(name, brand, entries):
    """The index page, in the brand's own tokens and fonts; brand may be None."""
    items = []
    for path, note in entries:
        items.append('      <li><a href="../%s">%s</a>%s</li>' % (
            html.escape(path, quote=True), html.escape(path), '\n        <p class="note">%s</p>' % html.escape(note) if note else ""))
    return _INDEX.format(project=html.escape(name), items="\n".join(items), **(_worn(brand) if brand else _PLAIN))


def _worn(brand):
    worn = {key: "var(%s)" % brand.token(role) for key, role in (("bg", "bg"), ("text", "text"), ("soft", "text-soft"), ("border", "border"), ("primary", "primary"))}
    worn.update({face: "var(%sfont-%s)" % (brand.prefix, face) for face in ("body", "heading", "code")})
    return dict(worn, links="".join("  %s\n" % l for l in brand.font_links) + '  <link rel="stylesheet" href="../.brand/tokens.css">\n')


def _load(folder):
    path = os.path.join(folder, "state.json")
    if not os.path.isfile(path):
        return {"entries": []}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _alive(state):
    """Whether the recorded process is still our server."""
    if not state.get("pid"):
        return False
    said = subprocess.run(["ps", "-p", str(state["pid"]), "-o", "command="], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    return b"http.server" in said.stdout


def _serve(root, folder):
    """Start the server; (its pid, its port). The port is free because the
    system chose it."""
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    with open(os.path.join(folder, "server.log"), "ab") as log:
        server = subprocess.Popen([sys.executable, "-I", "-c", _SERVER, str(port), root, folder, str(IDLE), str(LOOK)],
                                  stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)
    for _ in range(300):  # a limit that only catches a hang
        with socket.socket() as s:
            s.settimeout(0.2)
            if s.connect_ex(("127.0.0.1", port)) == 0:
                return server.pid, port
        if server.poll() is not None:
            break
        time.sleep(0.1)
    raise project.CannotJudge("the review server did not start; see %s" % os.path.join(folder, "server.log"))


def home(start):
    """The folder whose review is open here: the nearest one, walking up, that
    holds .petals-review/; else the project's root, or None."""
    here = os.path.abspath(start)
    while not os.path.isdir(os.path.join(here, FOLDER)):
        above = os.path.dirname(here)
        if above == here:
            return project.find_root(start)
        here = above
    return here


def show(root, name, written):
    """Serve pages petals made itself, {file name: text}, as the folder name of
    the review; the URL of their index. The project may have no brand."""
    folder = _open(root)
    os.makedirs(os.path.join(folder, name), exist_ok=True)
    for page, text in written.items():
        with open(os.path.join(folder, name, page), "w", encoding="utf-8") as f:
            f.write(text)
    return "%s/%s/index.html" % (_served(root, folder, _load(folder)), name)


def start(root, brand, pages):
    """Add pages, as (absolute path, note), to the review; the index's URL."""
    entries = []
    for path, note in pages:
        if not os.path.isfile(path):
            raise project.UsageError("no such page: %s" % path)
        rel = os.path.relpath(os.path.realpath(path), os.path.realpath(root))
        if rel.startswith(".."):
            raise project.UsageError("%s is outside the project %s" % (path, root))
        entries.append([rel, note])
    folder = _open(root)
    state = _load(folder)
    listed = [e[0] for e in state["entries"]]
    state["entries"] += [e for e in entries if e[0] not in listed]
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
        f.write(index(os.path.basename(root), brand, state["entries"]))
    return _served(root, folder, state) + "/index.html"


def _open(root):
    folder = os.path.join(root, FOLDER)
    os.makedirs(folder, exist_ok=True)
    _keep_out_of_commits(root)
    return folder


def _served(root, folder, state):
    """The review folder's URL, from the server that runs or a new one."""
    if not _alive(state):
        state["pid"], state["port"] = _serve(root, folder)
    with open(os.path.join(folder, "state.json"), "w", encoding="utf-8") as f:
        json.dump(state, f)
    return "http://127.0.0.1:%d/%s" % (state["port"], FOLDER)


def _keep_out_of_commits(root):
    # git says where the exclude file is: in a worktree .git is a file, not a folder
    where = git.ask(["rev-parse", "--git-path", "info/exclude"], root)
    if where is None:
        return
    path = os.path.join(root, where)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    have = ""
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            have = f.read()
    if FOLDER + "/" not in have.split("\n"):
        with open(path, "a", encoding="utf-8") as f:
            f.write(("" if not have or have.endswith("\n") else "\n") + FOLDER + "/\n")


def stop(root):
    """End the server and put the folder away; the folder when it is left."""
    folder = os.path.join(root, FOLDER)
    state = _load(folder)
    if _alive(state):
        os.kill(state["pid"], signal.SIGTERM)
    return folder if os.path.isdir(folder) and files.trash([folder]) else ""
