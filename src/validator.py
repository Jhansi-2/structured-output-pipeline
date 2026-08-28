from typing import Any, Dict

from pydantic import ValidationError

from src.schemas import ResumeData


class ValidationResult:
    """Represents either a successful validation or a failure."""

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
    Validate extracted data against the ResumeData schema.

    Returns:
        ValidationResult(valid=True, data=...)
        on success.

        ValidationResult(valid=False, errors=...)
        on validation failure.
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
            data=None,
            errors=exc.errors(),
        )