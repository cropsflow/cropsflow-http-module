from cropsflow.common.decorators import module
from .actions import *


@module(declarations=[HttpRequestAction, HttpGetAction, HttpPostAction, HttpDeleteAction, HttpPutAction])
class HttpModule:
    pass
