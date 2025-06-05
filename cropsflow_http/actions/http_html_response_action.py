from typing import Dict, Any

from cropsflow import action, Action, TaskContext
from cropsflow_dom.html import HTMLTaskContext

from ..contexts import HttpResponseTaskContext


@action(selector='http-html-response')
class HttpHTMLResponseAction(Action):
    async def run(self, context: HttpResponseTaskContext, options: Dict[str, Any] = {}) -> HTMLTaskContext:
        return HTMLTaskContext.fromstring(context.text)
