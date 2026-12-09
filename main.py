"""Write the Madam Moiselle DIY perfume recipe to /output/entry.txt."""
import os

ENTRY = (
    "Madam Moiselle (inspired-by): 10ml alcohol. "
    "Top: 3 orange, 2 mandarin, 2 bergamot, 1 orange blossom. "
    "Heart: 2 Turkish rose, 2 jasmine, 1 ylang-ylang, 1 mimosa. "
    "Base: 1 patchouli, 1 musk, 1 vanilla, 1 vetiver, 1 tonka, 1 opoponax. "
    "Shake; rest dark 2wks. Patch-test; avoid flame."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
