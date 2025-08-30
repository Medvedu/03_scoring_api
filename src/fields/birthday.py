import datetime

from src.fields.date import DateField


class BirthDayField(DateField):
    def validate(self, value):
        bd = super().validate(value)
        age = (datetime.date.today() - bd).days / 365.25
        if age > 70:
            raise ValueError("Возраст не может быть более 70 лет")

        return bd
