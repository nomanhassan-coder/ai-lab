from pathlib import Path

filename = input("Text file name: ").strip()
try:
    lines = Path(filename).read_text(encoding="utf-8").splitlines()
except OSError as error:
    raise SystemExit(f"Could not read {filename}: {error.strerror}.") from error

print(f"Lines: {len(lines)}")
print(f"Words: {sum(len(line.split()) for line in lines)}")
