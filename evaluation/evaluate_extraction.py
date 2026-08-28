import sys
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.extractor import ResumeExtractor
from src.validator import validate_resume


DATASET_PATH = Path(__file__).parent / "evaluation_dataset.json"


def normalize(value):
    if value is None:
        return None

    if isinstance(value, list):
        return sorted(
            str(item).strip().lower()
            for item in value
        )

    if isinstance(value, (int, float)):
        return float(value)

    return str(value).strip().lower()


def field_matches(actual, expected):
    return normalize(actual) == normalize(expected)


def main():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    extractor = ResumeExtractor()

    fields = [
        "name",
        "email",
        "phone",
        "job_title",
        "company",
        "experience_years",
        "skills",
        "education",
    ]

    total_fields = 0
    correct_fields = 0
    passed_samples = 0

    print("=" * 60)
    print("STRUCTURED OUTPUT EXTRACTION EVALUATION")
    print("=" * 60)

    for index, sample in enumerate(dataset, start=1):
        print(f"\nEvaluating sample {index}/{len(dataset)}...")

        try:
            result = extractor.extract(sample["text"])
            validation = validate_resume(result)

            if not validation.valid:
                print("  Validation: FAILED")
                continue

            actual = validation.data.model_dump()
            expected = sample["expected"]

            sample_correct = True

            for field in fields:
                total_fields += 1

                if field_matches(actual.get(field), expected.get(field)):
                    correct_fields += 1
                else:
                    sample_correct = False
                    print(
                        f"  {field}: "
                        f"expected={expected.get(field)!r}, "
                        f"actual={actual.get(field)!r}"
                    )

            if sample_correct:
                passed_samples += 1
                print("  Result: PASS")
            else:
                print("  Result: FAIL")

        except Exception as error:
            print(f"  ERROR: {error}")

    field_accuracy = (
        correct_fields / total_fields * 100
        if total_fields
        else 0
    )

    sample_accuracy = (
        passed_samples / len(dataset) * 100
        if dataset
        else 0
    )

    print("\n" + "=" * 60)
    print("FINAL EVALUATION RESULTS")
    print("=" * 60)
    print(f"Samples evaluated : {len(dataset)}")
    print(f"Fields evaluated  : {total_fields}")
    print(f"Correct fields    : {correct_fields}")
    print(f"Incorrect fields  : {total_fields - correct_fields}")
    print(f"Field accuracy    : {field_accuracy:.2f}%")
    print(f"Sample pass rate  : {sample_accuracy:.2f}%")
    print("=" * 60)


if __name__ == "__main__":
    main()
