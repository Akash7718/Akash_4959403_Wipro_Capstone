import subprocess
import sys


def main():
    command = [sys.executable, "-m", "behave"]
    return subprocess.call(command)


if __name__ == "__main__":
    raise SystemExit(main())
