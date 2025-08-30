__all__ = ["BaseField"]

import abc


class BaseField(abc.ABC):
    def __init__(self, required=False, nullable=False):
        self.required = required
        self.nullable = nullable

    @abc.abstractmethod
    def validate(self, value):
        pass
