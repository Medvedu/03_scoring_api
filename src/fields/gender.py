from src.fields.base import BaseField

UNKNOWN = 0
MALE = 1
FEMALE = 2
GENDERS = {
    UNKNOWN: "unknown",
    MALE: "male",
    FEMALE: "female",
}


class GenderField(BaseField):
    def validate(self, value):
        if not isinstance(value, int) or value not in (UNKNOWN, MALE, FEMALE):
            raise ValueError("Поле должно быть числом: 0, 1, либо 2")

        return value
