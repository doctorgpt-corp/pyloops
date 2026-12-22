from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_event_pattern_request import CreateEventPatternRequest
from ...models.event_pattern import EventPattern
from ...models.event_pattern_failure_response import EventPatternFailureResponse
from ...types import Response


def _get_kwargs(
    *,
    body: CreateEventPatternRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/event-patterns",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | EventPattern | EventPatternFailureResponse | None:
    if response.status_code == 201:
        response_201 = EventPattern.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = EventPatternFailureResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 405:
        response_405 = cast(Any, None)
        return response_405

    if response.status_code == 409:
        response_409 = EventPatternFailureResponse.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | EventPattern | EventPatternFailureResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateEventPatternRequest,
) -> Response[Any | EventPattern | EventPatternFailureResponse]:
    """Create an event pattern

     Create a custom event pattern with its event properties. Workflow event triggers can then use the
    event, and emails can use its properties. Event names are unique per team and case-sensitive.

    Args:
        body (CreateEventPatternRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EventPattern | EventPatternFailureResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateEventPatternRequest,
) -> Any | EventPattern | EventPatternFailureResponse | None:
    """Create an event pattern

     Create a custom event pattern with its event properties. Workflow event triggers can then use the
    event, and emails can use its properties. Event names are unique per team and case-sensitive.

    Args:
        body (CreateEventPatternRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EventPattern | EventPatternFailureResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateEventPatternRequest,
) -> Response[Any | EventPattern | EventPatternFailureResponse]:
    """Create an event pattern

     Create a custom event pattern with its event properties. Workflow event triggers can then use the
    event, and emails can use its properties. Event names are unique per team and case-sensitive.

    Args:
        body (CreateEventPatternRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EventPattern | EventPatternFailureResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateEventPatternRequest,
) -> Any | EventPattern | EventPatternFailureResponse | None:
    """Create an event pattern

     Create a custom event pattern with its event properties. Workflow event triggers can then use the
    event, and emails can use its properties. Event names are unique per team and case-sensitive.

    Args:
        body (CreateEventPatternRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EventPattern | EventPatternFailureResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
