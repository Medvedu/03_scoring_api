from src.fields.birthday import BirthDayField
from src.fields.char import CharField
from src.fields.email import EmailField
from src.fields.gender import GenderField
from src.fields.phone import PhoneField
from src.requests.base import BaseRequest


class OnlineScoreRequest(BaseRequest):
    first_name = CharField(required=False, nullable=True)
    last_name = CharField(required=False, nullable=True)
    email = EmailField(required=False, nullable=True)
    phone = PhoneField(required=False, nullable=True)
    birthday = BirthDayField(required=False, nullable=True)
    gender = GenderField(required=False, nullable=True)

    def __init__(self, data):
        super().__init__(data)

        has_phone_email = self.phone is not None and self.email is not None
        has_first_last = self.first_name is not None and self.last_name is not None
        has_gender_birthday = self.gender is not None and self.birthday is not None

        if not (has_phone_email or has_first_last or has_gender_birthday):
            raise ValueError(
                """
                    Запрос не соответствует ожиданиям, требуется отправить минимум один из наборов полей:
                        1. Телефон и почту;
                        2. Имя и фамилию;
                        3. Пол и дату рождения.
                """
            )
