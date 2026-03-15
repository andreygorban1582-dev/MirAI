"""Recon tools – WHOIS, DNS lookups, and other passive reconnaissance helpers."""

from __future__ import annotations

import socket


def whois_lookup(domain: str) -> dict[str, str]:
    """Perform a WHOIS lookup for *domain*.

    Args:
        domain: Domain name or IP address to query.

    Returns:
        Dict with parsed WHOIS fields (``'registrar'``, ``'creation_date'``, etc.).
    """
    # TODO: implement with python-whois library
    # import whois
    # result = whois.whois(domain)
    # return dict(result)
    return {"domain": domain}


def dns_lookup(
    hostname: str,
    record_type: str = "A",
) -> list[str]:
    """Resolve DNS records for *hostname*.

    Args:
        hostname: Hostname to resolve.
        record_type: DNS record type (``'A'``, ``'MX'``, ``'NS'``, …).

    Returns:
        List of resolved values.
    """
    # TODO: implement with dnspython for non-A records
    if record_type == "A":
        try:
            info = socket.getaddrinfo(hostname, None)
            return list({addr[4][0] for addr in info})
        except socket.gaierror:
            return []
    return []


def reverse_dns(ip: str) -> str:
    """Reverse-resolve an IP address to a hostname.

    Args:
        ip: IPv4 or IPv6 address.

    Returns:
        Hostname string, or empty string if resolution fails.
    """
    try:
        return socket.gethostbyaddr(ip)[0]
    except socket.herror:
        return ""


def get_headers(url: str) -> dict[str, str]:
    """Fetch HTTP response headers for *url*.

    Args:
        url: Target URL.

    Returns:
        Dict of header name → value.
    """
    # TODO: implement with httpx
    return {}
