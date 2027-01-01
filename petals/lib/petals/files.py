"""Reading a file's text, and putting files away. petals never deletes for
good: what it removes goes to the trash, and where there is no trash it names
the file and leaves it."""
import shutil
import subprocess


class NotText(Exception):
    """The bytes are not text petals can read, so there is nothing to judge by. Exit 3."""


def text(data, name):
    """The text of these bytes. A wrong guess would read as a clean page, so
    what is not UTF-8 is refused. Text holds no NUL; UTF-16 and most pictures do."""
    try:
        if b"\0" not in data:
            return data.decode("utf-8")
    except UnicodeDecodeError:
        pass
    raise NotText("%s is not UTF-8 text, so petals cannot judge by it. It reads the source of a picture or a page "
                  "(SVG, HTML, CSS, text), never a finished picture or clip. Save a text file as UTF-8." % name)


def read(path):
    """A file's text, or NotText. Every line break becomes a newline."""
    with open(path, "rb") as f:
        return text(f.read(), path).replace("\r\n", "\n").replace("\r", "\n")


def trash(paths):
    """The paths that could not be moved to the trash."""
    if not paths:
        return []
    if not shutil.which("trash"):
        return list(paths)
    return [p for p in paths if subprocess.run(["trash", p], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode]
