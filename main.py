"""qusez: compact text utility for ansi strip (python)"""
import sys

def run(args: list[str]) -> int:
    print("qusez: ansi-strip ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
