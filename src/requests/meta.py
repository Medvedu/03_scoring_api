__all__ = ["MetaRequest"]

from src.fields.base import BaseField


class MetaRequest(type):
    def __new__(cls, name, bases, attrs):
        fields = {k: v for k, v in attrs.items() if isinstance(v, BaseField)}
        attrs["_fields"] = fields

        instance = super().__new__(cls, name, bases, attrs)

        return instance
