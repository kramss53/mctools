# methods/__init__.py
from .http_flood import HTTPFlood
from .udp_flood import UDPFlood
from .tcp_syn import TCPSynFlood
from .slowloris import Slowloris
from .cloudflare_bypass import CloudflareBypass

__all__ = [
    'HTTPFlood',
    'UDPFlood',
    'TCPSynFlood',
    'Slowloris',
    'CloudflareBypass'
]