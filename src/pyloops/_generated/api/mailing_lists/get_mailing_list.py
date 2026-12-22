from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.mailing_list_failure_response import MailingListFailureResponse
from ...models.mailing_list_response import MailingListResponse
from ...types import Response


def _get_kwargs(
    mailing_list_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/mailing-lists/{mailing_list_id}".format(
            mailing_list_id=quote(str(mailing_list_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | MailingListFailureResponse | MailingListResponse | None:
    if response.status_code == 200:
        response_200 = MailingListResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = MailingListFailureResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = MailingListFailureResponse.from_dict(response.json())

        return response_404

    if response.status_code == 405:
        response_405 = cast(Any, None)
        return response_405

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | MailingListFailureResponse | MailingListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    mailing_list_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | MailingListFailureResponse | MailingListResponse]:
    """Get a mailing list

     Retrieve a single mailing list by ID.

    Args:
        mailing_list_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MailingListFailureResponse | MailingListResponse]
    """

    kwargs = _get_kwargs(
        mailing_list_id=mailing_list_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    mailing_list_id: str,
    *,
    client: AuthenticatedClient,
) -> Any | MailingListFailureResponse | MailingListResponse | None:
    """Get a mailing list

     Retrieve a single mailing list by ID.

    Args:
        mailing_list_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MailingListFailureResponse | MailingListResponse
    """

    return sync_detailed(
        mailing_list_id=mailing_list_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    mailing_list_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | MailingListFailureResponse | MailingListResponse]:
    """Get a mailing list

     Retrieve a single mailing list by ID.

    Args:
        mailing_list_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MailingListFailureResponse | MailingListResponse]
    """

    kwargs = _get_kwargs(
        mailing_list_id=mailing_list_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    mailing_list_id: str,
    *,
    client: AuthenticatedClient,
) -> Any | MailingListFailureResponse | MailingListResponse | None:
    """Get a mailing list

     Retrieve a single mailing list by ID.

    Args:
        mailing_list_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MailingListFailureResponse | MailingListResponse
    """

    return (
        await asyncio_detailed(
            mailing_list_id=mailing_list_id,
            client=client,
        )
    ).parsed
