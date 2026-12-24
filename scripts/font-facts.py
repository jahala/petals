#!/usr/bin/env python3
"""Write petals/data/fonts.tsv from Google Fonts' own list: every open-licensed
family with Latin letters, its category, and the upright and italic weights it
ships. Facts only: which faces suit a brand is a judgement, made elsewhere.

  curl -sSo fonts.json https://fonts.google.com/metadata/fonts
  python3 scripts/font-facts.py fonts.json > petals/data/fonts.tsv
"""
import json
import sys


def weights(family, italic):
    """"100..900" for a variable face, "400,700" for a static one."""
    named = sorted(int(k.rstrip("i")) for k in family["fonts"] if k.endswith("i") == italic)
    axis = next((a for a in family["axes"] if a["tag"] == "wght"), None)
    if named and axis:
        return "%d..%d" % (axis["min"], axis["max"])
    return ",".join(str(w) for w in named)


def main(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    listed = json.loads(text[text.index("{"):])["familyMetadataList"]
    rows = [(f["family"], f["category"], weights(f, False), weights(f, True)) for f in listed
            if f["isOpenSource"] and "latin" in f["subsets"] and not f["colorCapabilities"]]
    print("# family\tcategory\tupright weights\titalic weights. Written by scripts/font-facts.py from fonts.google.com/metadata/fonts")
    for row in sorted(rows):
        print("\t".join(row))


main(sys.argv[1])
