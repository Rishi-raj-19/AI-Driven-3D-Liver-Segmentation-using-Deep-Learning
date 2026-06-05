# list_files.py — quick diagnostic
import os, glob

DATA_DIR = r"C:/Users/rc670/Videos/Project X/Data_Train_Test"

patterns = ["**/*.nii", "**/*.nii.gz", "**/*.mha", "**/*.mhd", "**/*.npy", "**/*.npz"]
found = {}
total = 0
for p in patterns:
    matches = glob.glob(os.path.join(DATA_DIR, p), recursive=True)
    found[p] = len(matches)
    total += len(matches)

print("Search directory:", DATA_DIR)
print("Total files matching common medical-image patterns:", total)
for p, c in found.items():
    print(f"  {p}: {c}")

# print first few matches for each pattern
for p in patterns:
    matches = glob.glob(os.path.join(DATA_DIR, p), recursive=True)
    if matches:
        print(f"\nExample files for pattern {p}:")
        for m in matches[:10]:
            print(" ", m)
