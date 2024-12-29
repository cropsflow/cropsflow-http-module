import json
from dataclasses import dataclass

from .http_response_context import HttpResponseTaskContext


@dataclass()
class HttpJSONResponseTaskContext(HttpResponseTaskContext):

    @property
    def json(self):
        return json.loads(self.text)
