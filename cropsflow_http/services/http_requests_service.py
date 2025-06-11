from enum import Enum

import requests
from cropsflow.common import service, InjectionScope
from requests import Response


class HttpRequestMethod(Enum):
    GET = 'GET',
    POST = "POST",
    PUT = 'PUT',
    DELETE = 'DELETE'
    PATCH = 'PATCH'


@service(scope=InjectionScope.TRANSIENT)
class HttpRequestsService:
    @classmethod
    def get(cls, url: str, params: dict[str, any] = {}, **args) -> Response:
        response = cls.request(method=HttpRequestMethod.GET, url=url, params=params, **args)
        response.raise_for_status()
        response.close()
        return response

    @classmethod
    def post(cls, url: str, data: any, **args) -> Response:
        response = cls.request(method=HttpRequestMethod.POST, url=url, data=data, **args)
        response.raise_for_status()
        response.close()
        return response

    @classmethod
    def put(cls, url: str, data: any, params: dict[str, any] = {}, **args) -> Response:
        response = cls.request(method=HttpRequestMethod.PUT, url=url, data=data, params=params, **args)
        response.raise_for_status()
        response.close()
        return response

    @classmethod
    def delete(cls, url: str, params: dict[str, any] = {}, **args) -> Response:
        response = cls.request(method=HttpRequestMethod.DELETE, url=url, params=params, **args)
        response.raise_for_status()
        response.close()
        return response

    @classmethod
    def patch(cls, url: str, params: dict[str, any] = {}, **args) -> Response:
        response = cls.request(method=HttpRequestMethod.PATCH, url=url, params=params, **args)
        response.raise_for_status()
        response.close()
        return response

    @classmethod
    def request(cls,
                method: HttpRequestMethod,
                url: str,
                data: any = None,
                params: dict[str, any] = {},
                headers: dict[str, str] = {},
                cookies: dict[str, str] = {},
                allow_redirects: bool = True,
                timeout: int = None
                ) -> Response:
        return requests.request(
            method=method.name,
            url=url,
            data=data,
            params=params,
            headers=headers,
            cookies=cookies,
            allow_redirects=allow_redirects,
            timeout=timeout
        )
