"""API integrator – generic REST/GraphQL client helpers for agent use."""

from __future__ import annotations

from typing import Any


def get(url: str, headers: dict[str, str] | None = None, params: dict[str, Any] | None = None) -> dict[str, Any]:
    """Perform an HTTP GET request and return the parsed JSON response.

    Args:
        url: Endpoint URL.
        headers: Optional HTTP headers.
        params: Optional query parameters.

    Returns:
        Parsed JSON response as a dict (or ``{'raw': ...}`` for non-JSON).
    """
    # TODO: implement with httpx
    # import httpx
    # response = httpx.get(url, headers=headers, params=params)
    # response.raise_for_status()
    # return response.json()
    return {}


def post(
    url: str,
    data: dict[str, Any] | None = None,
    json: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Perform an HTTP POST request and return the parsed JSON response.

    Args:
        url: Endpoint URL.
        data: Form-encoded body.
        json: JSON body.
        headers: Optional HTTP headers.

    Returns:
        Parsed JSON response as a dict.
    """
    # TODO: implement with httpx
    return {}


def graphql(url: str, query: str, variables: dict[str, Any] | None = None, headers: dict[str, str] | None = None) -> dict[str, Any]:
    """Execute a GraphQL query.

    Args:
        url: GraphQL endpoint URL.
        query: GraphQL query string.
        variables: Optional query variables.
        headers: Optional HTTP headers.

    Returns:
        ``data`` field of the GraphQL response.
    """
    payload: dict[str, Any] = {"query": query}
    if variables:
        payload["variables"] = variables
    # TODO: implement with httpx
    return {}
