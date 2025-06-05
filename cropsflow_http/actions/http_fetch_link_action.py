import requests
from typing import Dict, Any
from cropsflow.common import action, Action, option, TaskContext
from cropsflow_dom.html import HTMLTaskContext
from lxml import html

from ..contexts import HttpResponseTaskContext


@action(selector="http-fetch-link-action", auto_next=False)
@option(key='base-url', meta_type=str, default='')
@option(key='xpath', meta_type=str, default=None)
@option(key='css', meta_type=str, default=None)
@option(key='headers', meta_type=dict, default={})
@option(key='params', meta_type=dict, default={})
@option(key='cookies', meta_type=dict, default={})
@option(key='timeout', meta_type=int, default=5)
@option(key='allow_redirects', meta_type=bool, default=True)
class HttpFetchLinkAction(Action):
    async def run(self, context: HTMLTaskContext, options: Dict[str, Any] = {}) -> TaskContext:
        base_url = options.get('base-url', '')
        xpath_selector: str = options.get('xpath', None)
        css_selector: str = options.get('css', None)
        headers = options.get("headers", {})
        params = options.get("params", {})
        cookies = options.get("cookies", {})
        timeout = options.get("timeout", 5)
        allow_redirects = options.get("allow_redirects", False)
        try:
            html_element: html.HtmlElement = None
            if css_selector is not None:
                html_element = context.find_elements_by_css(css_selector=css_selector)[0]
            if xpath_selector is not None:
                html_element = context.find_elements_by_xpath(xpath_selector=xpath_selector)[0]
            else:
                html_element = context.element

            url: str = html_element.get('src') if html_element is not None else None
            if url:
                response = requests.get(url=base_url + url, params=params, headers=headers, cookies=cookies, timeout=timeout, allow_redirects=allow_redirects)
                response.raise_for_status()
                response.close()
                return HttpResponseTaskContext(headers=response.headers, content=response.content, cookies=response.cookies, ok=response.ok,
                                               status_code=response.status_code, text=response.text)
            else:
                return context
        except requests.Timeout:
            print("The request timed out.")
        except requests.RequestException as e:
            print(f"An error occurred: {e}")
