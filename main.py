# makefun anchor 665bf92ab1946d708180df5f8f2ae8e28a36665d round 34590334
import os

# Single-sentence entry: the whole joke lives in one breath, no setup beyond it.
ENTRY = "It's 4:59 p.m. on a Friday, the build is green, and the one red test is flaky, because flaky tests never page anyone at 2 a.m."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
