"""Print the phone excuse and save it when the output path is writable."""

entry = "Maya, my last 1% replied 'yes, 6 a.m. run' to your boss. He's stretching."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
