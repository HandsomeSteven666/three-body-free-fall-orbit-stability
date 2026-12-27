#!/usr/bin/env python3
"""Restore exact source delta and compile the full restored source set."""
import argparse, hashlib, json, os, pathlib, subprocess, zipfile
HERE = pathlib.Path(__file__).resolve().parent
M = json.loads((HERE / "source-manifest.json").read_text())
def digest(b):
    return hashlib.sha256(b).hexdigest()
def rel(name):
    return pathlib.Path("Lean") / (name.replace(".", "/") + ".lean")
def restore(previous, output):
    previous = pathlib.Path(previous).resolve()
    if output.resolve() == previous:
        raise ValueError("Restore into a separate output directory")
    output.mkdir(parents=True, exist_ok=True)
    for name, expected in M["previous_source_hashes"].items():
        b = (previous / rel(name)).read_bytes()
        if digest(b) != expected:
            raise ValueError("Previous source SHA-256 mismatch: " + name)
        f = output / rel(name)
        f.parent.mkdir(parents=True, exist_ok=True)
        if f.resolve() != (previous / rel(name)).resolve():
            f.write_bytes(b)
    for name, info in M["volumes"].items():
        if digest((HERE / name).read_bytes()) != info["sha256"]:
            raise ValueError("Volume SHA-256 mismatch: " + name)
        with zipfile.ZipFile(HERE / name) as z:
            for mod, source in M["sources"].items():
                if source["volume"] != name:
                    continue
                b = z.read(source["member"])
                if digest(b) != source["sha256"]:
                    raise ValueError("Source SHA-256 mismatch: " + mod)
                f = output / rel(mod)
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(b)
    print("Restored and verified", len(set(M["previous_source_hashes"]) | set(M["sources"])), "sources")
def replay(output):
    src = output / "Lean"
    obj = output / "build"
    obj.mkdir(parents=True, exist_ok=True)
    modules = dict(M["previous_source_hashes"])
    modules.update({n: p["sha256"] for n, p in M["sources"].items()})
    done, visiting = set(), set()
    env = os.environ.copy()
    env["LEAN_PATH"] = str(obj) + os.pathsep + env.get("LEAN_PATH", "")
    def run(name):
        if name in done:
            return
        if name in visiting:
            raise ValueError("Import cycle: " + name)
        visiting.add(name)
        path = output / rel(name)
        if digest(path.read_bytes()) != modules[name]:
            raise ValueError("Source SHA-256 mismatch: " + name)
        for line in path.read_text().splitlines():
            if line.startswith("import "):
                for dep in line[7:].split():
                    if dep in modules:
                        run(dep)
        target = obj / (name.replace(".", "/") + ".olean")
        target.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["lean", "-j", "1", "-s", "65536", "--root=" + str(src), "-o", str(target), str(path)], env=env, check=True)
        done.add(name)
        visiting.remove(name)
    for name in M["roots"]:
        run(name)
    for name in sorted(modules):
        run(name)
    print("Compiled", len(done), "source modules")
if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=["restore", "replay"])
    p.add_argument("--previous")
    p.add_argument("--output", type=pathlib.Path, required=True)
    args = p.parse_args()
    if args.action == "restore":
        if not args.previous:
            p.error("restore requires --previous")
        restore(args.previous, args.output.resolve())
    else:
        replay(args.output.resolve())
