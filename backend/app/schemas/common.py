import re
from datetime import date
from typing import Annotated

from pydantic import BeforeValidator


def validate_iso_date(value: object) -> object:
    if type(value) is date:
        return value

    if (
        not isinstance(value, str)
        or re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}",
            value,
        ) is None
    ):
        raise ValueError(
            "Data trebuie sa fie in formatul YYYY-MM-DD."
        )

    return value


ISODate = Annotated[date, BeforeValidator(validate_iso_date)]
