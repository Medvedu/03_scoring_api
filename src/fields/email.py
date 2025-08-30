from src.fields.char import CharField


class EmailField(CharField):
    def validate(self, value):
        value = super().validate(value)
        if "@" not in value:
            # Лучше, конечно же, использовать py3-validate-email
            raise ValueError("Email должен содержать '@'")

        return value
