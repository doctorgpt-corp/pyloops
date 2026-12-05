from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.feedback_failure_response import FeedbackFailureResponse
from ...models.send_feedback_body import SendFeedbackBody
from ...models.send_feedback_response import SendFeedbackResponse
from ...types import Response


def _get_kwargs(
    *,
    body: SendFeedbackBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/feedback",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | FeedbackFailureResponse | SendFeedbackResponse | None:
    if response.status_code == 201:
        response_201 = SendFeedbackResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = FeedbackFailureResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 405:
        response_405 = cast(Any, None)
        return response_405

    if response.status_code == 429:
        response_429 = FeedbackFailureResponse.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | FeedbackFailureResponse | SendFeedbackResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SendFeedbackBody,
) -> Response[Any | FeedbackFailureResponse | SendFeedbackResponse]:
    """Send feedback

     Send feedback to the Loops team. Use this to report a missing capability or feature request, a bug,
    or something confusing in the API. A team can send 20 reports in a rolling 24 hour window. Requests
    made with an OAuth token can ask to be emailed when the request ships with `notifyWhenAvailable`;
    requests made with an API key ignore `notifyWhenAvailable`.

    Args:
        body (SendFeedbackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FeedbackFailureResponse | SendFeedbackResponse]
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
    body: SendFeedbackBody,
) -> Any | FeedbackFailureResponse | SendFeedbackResponse | None:
    """Send feedback

     Send feedback to the Loops team. Use this to report a missing capability or feature request, a bug,
    or something confusing in the API. A team can send 20 reports in a rolling 24 hour window. Requests
    made with an OAuth token can ask to be emailed when the request ships with `notifyWhenAvailable`;
    requests made with an API key ignore `notifyWhenAvailable`.

    Args:
        body (SendFeedbackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FeedbackFailureResponse | SendFeedbackResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SendFeedbackBody,
) -> Response[Any | FeedbackFailureResponse | SendFeedbackResponse]:
    """Send feedback

     Send feedback to the Loops team. Use this to report a missing capability or feature request, a bug,
    or something confusing in the API. A team can send 20 reports in a rolling 24 hour window. Requests
    made with an OAuth token can ask to be emailed when the request ships with `notifyWhenAvailable`;
    requests made with an API key ignore `notifyWhenAvailable`.

    Args:
        body (SendFeedbackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FeedbackFailureResponse | SendFeedbackResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SendFeedbackBody,
) -> Any | FeedbackFailureResponse | SendFeedbackResponse | None:
    """Send feedback

     Send feedback to the Loops team. Use this to report a missing capability or feature request, a bug,
    or something confusing in the API. A team can send 20 reports in a rolling 24 hour window. Requests
    made with an OAuth token can ask to be emailed when the request ships with `notifyWhenAvailable`;
    requests made with an API key ignore `notifyWhenAvailable`.

    Args:
        body (SendFeedbackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FeedbackFailureResponse | SendFeedbackResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
