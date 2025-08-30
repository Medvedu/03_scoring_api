from src.fields.client_ids import ClientIDsField
from src.fields.date import DateField
from src.requests.base import BaseRequest


class ClientsInterestsRequest(BaseRequest):
    client_ids = ClientIDsField(required=True, nullable=False)
    date = DateField(required=False, nullable=True)
