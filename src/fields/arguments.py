__all__ = ["ArgumentsField"]

from src.fields.base import BaseField


class ArgumentsField(BaseField):
    def validate(self, value):
        if not isinstance(value, dict):
            raise ValueError("Ожидается словарь")

        return value
