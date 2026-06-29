from pathlib import Path

# YOLO labels folder
labels_dir = Path(
    "../storage/yolo_exports/dataset_version_1/labels"
)

total_files = 0
empty_files = 0
non_empty_files = 0

empty_file_names = []
non_empty_file_names = []

for txt_file in labels_dir.glob("*.txt"):

    total_files += 1

    content = txt_file.read_text(
        encoding="utf-8"
    ).strip()

    if content:
        non_empty_files += 1
        non_empty_file_names.append(
            txt_file.name
        )
    else:
        empty_files += 1
        empty_file_names.append(
            txt_file.name
        )

print("=" * 50)
print("YOLO LABEL ANALYSIS")
print("=" * 50)

print(f"Total TXT Files      : {total_files}")
print(f"Empty TXT Files      : {empty_files}")
print(f"Non-Empty TXT Files  : {non_empty_files}")

print("\nEMPTY FILES:")
for file in empty_file_names:
    print(file)

print("\nNON-EMPTY FILES:")
for file in non_empty_file_names:
    print(file)