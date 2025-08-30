__all__ = ["BaseRequest"]


from src.requests.meta import MetaRequest


class BaseRequest(metaclass=MetaRequest):
    def __init__(self, data):
        errors = []

        for fname, field in self._fields.items():
            if fname not in data:
                if field.required:
                    errors.append(f"{fname} обязательно к заполнению")

                setattr(self, fname, None)
                continue

            val = data[fname]
            if val is None or (isinstance(val, str) and val == ""):
                if not field.nullable:
                    errors.append(f"{fname} должно содержать значение")
                setattr(self, fname, None)
                continue

            try:
                setattr(self, fname, field.validate(val))
            except ValueError as e:
                errors.append(f"{fname}: {str(e)}")

        if errors:
            raise ValueError(", ".join(errors))
