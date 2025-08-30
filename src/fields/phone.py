from src.fields.base import BaseField


class PhoneField(BaseField):
    def validate(self, value):
        if isinstance(value, int):
            value = str(value)

        if not isinstance(value, str):
            raise ValueError("Поле обязано быть строкой, либо числом")

        if len(value) != 11 or not value.startswith("7") or not value.isdigit():
            raise ValueError("Должен содержать 11 цифр и начинаться с '7'")

        return value
