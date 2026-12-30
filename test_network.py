import socket
from network import get_diagnostic, resolve_domain


def test_no_network():
    assert get_diagnostic(None, None, False) == "No network connection"


def test_dns_failure():
    result = get_diagnostic("192.168.1.12", None, True)
    assert (
        result == "Network connection is available, but the domain cannot be resolved"
    )


def test_host_unreachable():
    result = get_diagnostic("192.168.1.12", "142.251.128.46", False)
    assert result == "Network connection is available, but the host is not reachable"


def test_all_ok():
    result = get_diagnostic("192.168.1.12", "142.251.128.46", True)
    assert result == "Network connection is available and the domain can be resolved"


def test_nothing_reachable():
    result = get_diagnostic("192.168.1.12", None, False)
    assert (
        result == "Host and domain are not reachable. Check the Wi-Fi, cable or router"
    )


def test_resolve_domain_ok(monkeypatch):
    def fake_lookup(domain):
        return "1.2.3.4"

    monkeypatch.setattr("socket.gethostbyname", fake_lookup)
    assert resolve_domain("example.com") == "1.2.3.4"


def test_resolve_domain_fails(monkeypatch):
    def fake_lookup(domain):
        raise socket.gaierror

    monkeypatch.setattr("socket.gethostbyname", fake_lookup)
    assert resolve_domain("example.com") is None
