from datetime import datetime

from src.fields.base import BaseField


class DateField(BaseField):
    def validate(self, value):
        if not isinstance(value, str):
            raise ValueError("Неподдерживаемый тип данных")
        try:
            return datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Формат даты не соответствует ожиданиям: DD.MM.YYYY")
