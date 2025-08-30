from src.fields.base import BaseField


class ClientIDsField(BaseField):
    def validate(self, value):
        if not isinstance(value, list) or not all(isinstance(x, int) for x in value):
            raise ValueError("Ожидается лист целочисленных чисел")

        if len(value) == 0:
            raise ValueError("Лист не может быть пустым")

        return value
