import sys
import json
from pathlib import Path

# ---------------------------------------------------------
# Make project root available so "src" can be imported
# ---------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.extractor import ResumeExtractor
from src.validator import validate_resume


# ---------------------------------------------------------
# Dataset path
# ---------------------------------------------------------
DATASET_PATH = Path(__file__).parent / "evaluation_dataset.json"


# ---------------------------------------------------------
# Fields that will be evaluated
# ---------------------------------------------------------
FIELDS = [
    "name",
    "email",
    "phone",
    "job_title",
    "company",
    "experience_years",
    "skills",
    "education",
]


# ---------------------------------------------------------
# Normalize values before comparison
# ---------------------------------------------------------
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


# ---------------------------------------------------------
# Compare actual and expected values
# ---------------------------------------------------------
def field_matches(actual, expected):
    return normalize(actual) == normalize(expected)


# ---------------------------------------------------------
# Main evaluation
# ---------------------------------------------------------
def main():

    # -----------------------------------------------------
    # Check dataset
    # -----------------------------------------------------
    if not DATASET_PATH.exists():
        print("ERROR: Evaluation dataset not found.")
        print(f"Expected file: {DATASET_PATH}")
        return

    try:
        with open(DATASET_PATH, "r", encoding="utf-8") as file:
            dataset = json.load(file)
    except json.JSONDecodeError as error:
        print("ERROR: evaluation_dataset.json contains invalid JSON.")
        print(error)
        return

    if not dataset:
        print("ERROR: Evaluation dataset is empty.")
        return

    # -----------------------------------------------------
    # Create extractor
    # -----------------------------------------------------
    extractor = ResumeExtractor()

    total_fields = 0
    correct_fields = 0

    evaluated_samples = 0
    passed_samples = 0
    failed_samples = 0
    skipped_samples = 0

    # -----------------------------------------------------
    # Header
    # -----------------------------------------------------
    print("=" * 60)
    print("STRUCTURED OUTPUT EXTRACTION EVALUATION")
    print("=" * 60)

    print(f"Dataset samples : {len(dataset)}")
    print(f"Fields/sample   : {len(FIELDS)}")

    # -----------------------------------------------------
    # Evaluate every sample
    # -----------------------------------------------------
    for index, sample in enumerate(dataset, start=1):

        print(
            f"\nEvaluating sample "
            f"{index}/{len(dataset)}..."
        )

        try:

            # ---------------------------------------------
            # Extract structured data
            # ---------------------------------------------
            result = extractor.extract(
                sample["text"]
            )

            # ---------------------------------------------
            # Validate extracted data
            # ---------------------------------------------
            validation = validate_resume(result)

            if not validation.valid:

                print("  Validation: FAILED")

                for error in validation.errors:
                    print(f"    - {error}")

                skipped_samples += 1
                continue

            # ---------------------------------------------
            # Convert validated model to dictionary
            # ---------------------------------------------
            actual = validation.data.model_dump()

            expected = sample["expected"]

            sample_correct = True

            # ---------------------------------------------
            # Compare all fields
            # ---------------------------------------------
            for field in FIELDS:

                total_fields += 1

                actual_value = actual.get(field)
                expected_value = expected.get(field)

                if field_matches(
                    actual_value,
                    expected_value
                ):
                    correct_fields += 1

                else:

                    sample_correct = False

                    print(
                        f"  {field}: "
                        f"expected={expected_value!r}, "
                        f"actual={actual_value!r}"
                    )

            # ---------------------------------------------
            # Sample result
            # ---------------------------------------------
            evaluated_samples += 1

            if sample_correct:

                passed_samples += 1
                print("  Result: PASS")

            else:

                failed_samples += 1
                print("  Result: FAIL")

        # -------------------------------------------------
        # Handle Gemini/API quota errors
        # -------------------------------------------------
        except Exception as error:

            error_text = str(error)

            if (
                "429" in error_text
                or "RESOURCE_EXHAUSTED" in error_text
                or "quota" in error_text.lower()
            ):

                print("  API QUOTA EXCEEDED")
                print(
                    "  This sample was not counted "
                    "as evaluated."
                )

                skipped_samples += 1

                print(
                    "\nEvaluation stopped because the "
                    "Gemini API quota was exceeded."
                )

                break

            # ---------------------------------------------
            # Handle other errors
            # ---------------------------------------------
            else:

                print(
                    f"  ERROR: {error}"
                )

                skipped_samples += 1

    # -----------------------------------------------------
    # Calculate metrics
    # -----------------------------------------------------
    if total_fields > 0:
        field_accuracy = (
            correct_fields
            / total_fields
            * 100
        )
    else:
        field_accuracy = 0.0

    if evaluated_samples > 0:
        sample_accuracy = (
            passed_samples
            / evaluated_samples
            * 100
        )
    else:
        sample_accuracy = 0.0

    # -----------------------------------------------------
    # Final results
    # -----------------------------------------------------
    print("\n" + "=" * 60)
    print("FINAL EVALUATION RESULTS")
    print("=" * 60)

    print(
        f"Dataset samples    : {len(dataset)}"
    )

    print(
        f"Samples evaluated  : {evaluated_samples}"
    )

    print(
        f"Samples skipped    : {skipped_samples}"
    )

    print(
        f"Fields evaluated   : {total_fields}"
    )

    print(
        f"Correct fields     : {correct_fields}"
    )

    print(
        f"Incorrect fields   : "
        f"{total_fields - correct_fields}"
    )

    print(
        f"Passed samples     : {passed_samples}"
    )

    print(
        f"Failed samples     : {failed_samples}"
    )

    print(
        f"Field accuracy     : "
        f"{field_accuracy:.2f}%"
    )

    print(
        f"Sample pass rate   : "
        f"{sample_accuracy:.2f}%"
    )

    print("=" * 60)

    # -----------------------------------------------------
    # Evaluation status
    # -----------------------------------------------------
    if evaluated_samples < len(dataset):

        print(
            "\nWARNING:"
        )

        print(
            "Not all dataset samples were evaluated."
        )

        print(
            "Do NOT report this run as the final "
            "50+ sample accuracy."
        )

    else:

        print(
            "\nAll dataset samples were evaluated."
        )

        if len(dataset) >= 50:

            print(
                "This satisfies the 50+ sample "
                "evaluation requirement."
            )

        else:

            print(
                "WARNING: Dataset contains fewer "
                "than 50 samples."
            )


# ---------------------------------------------------------
# Entry point
# ---------------------------------------------------------
if __name__ == "__main__":
    main()