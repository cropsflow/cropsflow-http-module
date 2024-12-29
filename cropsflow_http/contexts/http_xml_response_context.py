import xml.etree.ElementTree as ET
from dataclasses import dataclass

from .http_response_context import HttpResponseTaskContext


@dataclass()
class HttpXMLResponseTaskContext(HttpResponseTaskContext):

    @property
    def xml(self) -> ET.Element:
        return ET.fromstring(self.text)
