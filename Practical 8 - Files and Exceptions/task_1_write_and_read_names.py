from pathlib import Path

names = [input(f"Name {index}: ").strip() for index in range(1, 6)]
Path("names.txt").write_text("\n".join(names) + "\n", encoding="utf-8")

print("Names in file:")
for name in Path("names.txt").read_text(encoding="utf-8").splitlines():
    print(name)
