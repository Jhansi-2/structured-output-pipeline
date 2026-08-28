from typing import Any, Dict

from pydantic import ValidationError

from src.schemas import ResumeData


class ValidationResult:
    """Stores validation results."""

    def __init__(
        self,
        valid: bool,
        data: ResumeData | None = None,
        errors: list[dict[str, Any]] | None = None,
    ):
        self.valid = valid
        self.data = data
        self.errors = errors or []


def validate_resume(data: Dict[str, Any]) -> ValidationResult:
    """
    Validate extracted resume data against the ResumeData schema.
    """

    try:
        validated_data = ResumeData.model_validate(data)

        return ValidationResult(
            valid=True,
            data=validated_data,
        )

    except ValidationError as exc:
        return ValidationResult(
            valid=False,
            errors=exc.errors(),
        )