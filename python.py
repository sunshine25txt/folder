from pathlib import Path

ROOT = Path("/run/media/cse_adi/CODE/GO")

if not ROOT.exists():
    print(f"Drive not found: {ROOT}")
    exit()

print("Drive found")

folders = [
    "Projects/Active",
    "Projects/Learning",
    "Projects/University",
    "Projects/Archived",

    "Resources/PDFs",
    "Resources/Notes",
    "Resources/Prompts",
    "Resources/CheatSheets",

    "Career/Resume",
    "Career/Portfolio",
    "Career/Certificates",

    "Skills/Linux",
    "Skills/Python",
    "Skills/Web",
    "Skills/AI",

    "Templates"
]
for folder in folders:
    (ROOT / folder).mkdir(parents=True, exist_ok=True)
print("Folder structure created successfully!")
