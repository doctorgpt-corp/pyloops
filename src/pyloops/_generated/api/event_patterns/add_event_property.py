from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.event_pattern import EventPattern
from ...models.event_pattern_failure_response import EventPatternFailureResponse
from ...models.event_property_request import EventPropertyRequest
from ...types import Response


def _get_kwargs(
    event_pattern_id: str,
    *,
    body: EventPropertyRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/event-patterns/{event_pattern_id}/properties".format(
            event_pattern_id=quote(str(event_pattern_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | EventPattern | EventPatternFailureResponse | None:
    if response.status_code == 200:
        response_200 = EventPattern.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = EventPatternFailureResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = EventPatternFailureResponse.from_dict(response.json())

        return response_404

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
    event_pattern_id: str,
    *,
    client: AuthenticatedClient,
    body: EventPropertyRequest,
) -> Response[Any | EventPattern | EventPatternFailureResponse]:
    """Add an event property

     Add one event property to a custom event pattern. Event patterns from incoming webhooks cannot have
    event properties.

    Args:
        event_pattern_id (str):
        body (EventPropertyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EventPattern | EventPatternFailureResponse]
    """

    kwargs = _get_kwargs(
        event_pattern_id=event_pattern_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    event_pattern_id: str,
    *,
    client: AuthenticatedClient,
    body: EventPropertyRequest,
) -> Any | EventPattern | EventPatternFailureResponse | None:
    """Add an event property

     Add one event property to a custom event pattern. Event patterns from incoming webhooks cannot have
    event properties.

    Args:
        event_pattern_id (str):
        body (EventPropertyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EventPattern | EventPatternFailureResponse
    """

    return sync_detailed(
        event_pattern_id=event_pattern_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    event_pattern_id: str,
    *,
    client: AuthenticatedClient,
    body: EventPropertyRequest,
) -> Response[Any | EventPattern | EventPatternFailureResponse]:
    """Add an event property

     Add one event property to a custom event pattern. Event patterns from incoming webhooks cannot have
    event properties.

    Args:
        event_pattern_id (str):
        body (EventPropertyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EventPattern | EventPatternFailureResponse]
    """

    kwargs = _get_kwargs(
        event_pattern_id=event_pattern_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    event_pattern_id: str,
    *,
    client: AuthenticatedClient,
    body: EventPropertyRequest,
) -> Any | EventPattern | EventPatternFailureResponse | None:
    """Add an event property

     Add one event property to a custom event pattern. Event patterns from incoming webhooks cannot have
    event properties.

    Args:
        event_pattern_id (str):
        body (EventPropertyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EventPattern | EventPatternFailureResponse
    """

    return (
        await asyncio_detailed(
            event_pattern_id=event_pattern_id,
            client=client,
            body=body,
        )
    ).parsed
