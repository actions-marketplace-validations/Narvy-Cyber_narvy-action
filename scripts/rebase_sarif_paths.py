"""Make SARIF file paths relative to the repository root.

narvy scan writes paths relative to the scanned folder. When that folder is a
subfolder of the repository, code scanning needs the subfolder prefix to link
each alert to its file. Usage: rebase_sarif_paths.py SARIF_FILE PREFIX
"""
import json
import sys


def _rebase(node, prefix):
    if isinstance(node, dict):
        loc = node.get("artifactLocation")
        if isinstance(loc, dict):
            uri = loc.get("uri")
            if (isinstance(uri, str) and uri and "uriBaseId" not in loc
                    and "://" not in uri and not uri.startswith("/")
                    and not uri.startswith(prefix + "/")):
                while uri.startswith("./"):
                    uri = uri[2:]
                loc["uri"] = prefix + "/" + uri
        for value in node.values():
            _rebase(value, prefix)
    elif isinstance(node, list):
        for value in node:
            _rebase(value, prefix)


def main():
    path, prefix = sys.argv[1], sys.argv[2].strip("/")
    if not prefix or prefix == ".":
        return
    with open(path, encoding="utf-8") as fh:
        sarif = json.load(fh)
    for run in sarif.get("runs", []):
        _rebase(run.get("results", []), prefix)
        _rebase(run.get("artifacts", []), prefix)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(sarif, fh, indent=2)


if __name__ == "__main__":
    main()
