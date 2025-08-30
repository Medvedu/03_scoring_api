from src.fields.base import BaseField


class CharField(BaseField):
    def validate(self, value):
        if not isinstance(value, str):
            raise ValueError("Должно быть строкой")
        return value
