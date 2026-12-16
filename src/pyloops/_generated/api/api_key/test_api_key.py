from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.expired_api_key_response import ExpiredApiKeyResponse
from ...models.test_api_key_response_200 import TestApiKeyResponse200
from ...models.test_api_key_response_401_type_0 import TestApiKeyResponse401Type0
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/api-key",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ExpiredApiKeyResponse | TestApiKeyResponse401Type0 | TestApiKeyResponse200 | None:
    if response.status_code == 200:
        response_200 = TestApiKeyResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:

        def _parse_response_401(data: object) -> ExpiredApiKeyResponse | TestApiKeyResponse401Type0:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_401_type_0 = TestApiKeyResponse401Type0.from_dict(data)

                return response_401_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_401_type_1 = ExpiredApiKeyResponse.from_dict(data)

            return response_401_type_1

        response_401 = _parse_response_401(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ExpiredApiKeyResponse | TestApiKeyResponse401Type0 | TestApiKeyResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ExpiredApiKeyResponse | TestApiKeyResponse401Type0 | TestApiKeyResponse200]:
    """API key

     Test your API key and get team context.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExpiredApiKeyResponse | TestApiKeyResponse401Type0 | TestApiKeyResponse200]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ExpiredApiKeyResponse | TestApiKeyResponse401Type0 | TestApiKeyResponse200 | None:
    """API key

     Test your API key and get team context.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExpiredApiKeyResponse | TestApiKeyResponse401Type0 | TestApiKeyResponse200
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ExpiredApiKeyResponse | TestApiKeyResponse401Type0 | TestApiKeyResponse200]:
    """API key

     Test your API key and get team context.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExpiredApiKeyResponse | TestApiKeyResponse401Type0 | TestApiKeyResponse200]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ExpiredApiKeyResponse | TestApiKeyResponse401Type0 | TestApiKeyResponse200 | None:
    """API key

     Test your API key and get team context.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExpiredApiKeyResponse | TestApiKeyResponse401Type0 | TestApiKeyResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
