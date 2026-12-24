#!/usr/bin/env python3
"""Restore the exact delta source set and optionally compile it in dependency order."""
import argparse, hashlib, json, os, pathlib, subprocess, zipfile
HERE = pathlib.Path(__file__).resolve().parent
M = json.loads((HERE / "source-manifest.json").read_text())
def digest(b):
    return hashlib.sha256(b).hexdigest()
def restore(baseline, output):
    output.mkdir(parents=True, exist_ok=True)
    base = pathlib.Path(baseline)
    if digest(base.read_bytes()) != M["baseline_sha256"]:
        raise ValueError("Baseline SHA-256 mismatch")
    for name, info in M["volumes"].items():
        if digest((HERE / name).read_bytes()) != info["sha256"]:
            raise ValueError("Delta archive SHA-256 mismatch: " + name)
    archives = {"baseline": zipfile.ZipFile(base)}
    archives.update({n: zipfile.ZipFile(HERE/n) for n in M["volumes"]})
    try:
        for name, info in M["sources"].items():
            if "baseline_member" in info:
                b = archives["baseline"].read(info["baseline_member"])
            else:
                b = archives[info["volume"]].read(info["member"])
            if digest(b) != info["sha256"]:
                raise ValueError("Source SHA-256 mismatch: "+name)
            dest = output / "Lean" / (name.replace(".", "/") + ".lean")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(b)
    finally:
        for z in archives.values(): z.close()
    print("Restored and verified", len(M["sources"]), "sources")
def replay(output):
    src = output / "Lean"
    obj = output / "build"
    obj.mkdir(parents=True, exist_ok=True)
    modules = M["sources"]
    done, visiting = set(), set()
    env = os.environ.copy()
    env["LEAN_PATH"] = str(obj) + os.pathsep + env.get("LEAN_PATH", "")
    def run(name):
        if name in done: return
        if name in visiting: raise ValueError("Import cycle: " + name)
        visiting.add(name)
        path = src / (name.replace(".", "/") + ".lean")
        if digest(path.read_bytes()) != modules[name]["sha256"]:
            raise ValueError("Source SHA-256 mismatch: " + name)
        for line in path.read_text().splitlines():
            if line.startswith("import "):
                for dep in line[7:].split():
                    if dep in modules: run(dep)
        target = obj / (name.replace(".", "/") + ".olean")
        target.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["lean","-j","1","-s","65536","--root="+str(src),"-o",str(target),str(path)],env=env,check=True)
        done.add(name)
        visiting.remove(name)
    for name in M["roots"]: run(name)
    for name in sorted(modules): run(name)
    print("Compiled", len(done), "source modules")
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["restore","replay"])
    parser.add_argument("--baseline")
    parser.add_argument("--output", required=True, type=pathlib.Path)
    args = parser.parse_args()
    output = args.output.resolve()
    if args.action == "restore":
        if not args.baseline: parser.error("restore requires --baseline")
        restore(args.baseline, output)
    else:
        replay(output)
