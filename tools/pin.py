"""Print a proposed package entry from Git objects, leaving the index untouched."""
import argparse
import hashlib
import json
import re
import subprocess

from rattle_pkg.catalog import Catalog, PACKAGE, TARGET, validate_pin


def propose(item, checkout, target):
    name = item["name"]
    if not PACKAGE.fullmatch(name) or not item["url"].endswith("/" + name) or not TARGET.fullmatch(target):
        raise ValueError("Expected canonical repository name and //package:target")

    def git(*args):
        return subprocess.check_output(["git", "-C", checkout, *args])

    revision = git("rev-parse", "--verify", "HEAD^{commit}").decode().strip()

    def blob(path):
        return git("cat-file", "blob", f"{revision}:{path}")

    module = re.search(rb'(?m)^module\(\s*name\s*=\s*"([^"]+)"', blob("MODULE.bazel"))
    if not module:
        raise ValueError("Expected a module declaration")
    package, rule = target[2:].split(":")
    build = blob(package + "/BUILD.bazel").decode()
    rules = re.findall(r"^rattle_library\((.*?)^\)", build, re.M | re.S)
    if not any(re.search(rf'\bname\s*=\s*"{rule}"', block) and '"//visibility:public"' in block
               for block in rules):
        raise ValueError("Check the public rattle_library target")
    if not blob("SOUNDNESS.md").strip():
        raise ValueError("Empty proof notes")
    skill = blob(f"skills/{name}/SKILL.md")
    record = dict(url=item["url"], revision=revision, module=module[1].decode(),
                  target=target, skill_sha256=hashlib.sha256(skill).hexdigest())
    validate_pin(record)
    return {name: record}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("checkout")
    parser.add_argument("target")
    args = parser.parse_args()
    try:
        print(json.dumps(propose(Catalog().get(args.name), args.checkout, args.target),
                         sort_keys=True, indent=2))
    except (ValueError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
