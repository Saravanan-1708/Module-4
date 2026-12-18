
with open(r"d:\python module\Module-4\story.txt", "w") as f:
    f.write("The sun was bright.\n")
    f.write("A bird sang a song.\n")
    f.write("Time passed slowly.\n")
    f.write("Everyone went home.\n")


count = 0

with open(r"d:\python module\Module-4\story.txt", "r") as f:
    for line in f:
        if not line.startswith('T'):
            count += 1

print("Number of lines not starting with 'T':", count)