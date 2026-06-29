from pathlib import Path

labels_dir = Path(
    "../storage/yolo_exports/dataset_version_1/labels"
)

total_annotations = 0

for txt_file in labels_dir.glob("*.txt"):

    content = txt_file.read_text(
        encoding="utf-8"
    ).strip()

    if content:

        annotation_count = len(
            content.splitlines()
        )

        total_annotations += (
            annotation_count
        )

        print(
            f"{txt_file.name} -> "
            f"{annotation_count} annotations"
        )

print("\nTotal annotations:",
      total_annotations)