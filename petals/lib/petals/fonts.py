"""The file of a brand's heading face, from the stylesheet the brand itself
loads. The request says which font is wanted and nothing about the project.
"""
import re
import urllib.error
import urllib.request

from . import css
from .brand import BrandError


def heading(brand):
    """The bytes of the heading face at the weight of the largest heading."""
    family, weight, _ = brand.heading
    links = [m.group(1).replace("&amp;", "&") for m in (re.search(r'href="(https://[^"]+)"', link) for link in brand.font_links if "stylesheet" in link) if m]
    for link in links:
        for block in css.parse(_get(link).decode("utf-8", "replace")).blocks:
            said = {d.name: d.value.strip("'\" ") for d in block.declarations}
            file = re.search(r"url\(['\"]?(https://[^)'\"]+\.ttf)", said.get("src", ""))
            if file and said.get("font-family", "").lower() == family.lower() and said.get("font-style", "normal") == "normal" and said.get("font-weight") == str(weight):
                return _get(file.group(1))
    raise BrandError("typography.md loads no font file for %s at weight %s; give the file with --font <file.ttf>" % (family, weight))


def _get(address):
    try:
        with urllib.request.urlopen(urllib.request.Request(address, headers={"User-Agent": "petals"}), timeout=30) as said:
            return said.read()
    except (urllib.error.URLError, OSError) as why:
        raise BrandError("could not fetch %s (%s); give the heading face with --font <file.ttf>" % (address, why)) from why
