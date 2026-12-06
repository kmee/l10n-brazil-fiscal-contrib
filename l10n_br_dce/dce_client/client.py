# Copyright 2026 KMEE
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
"""Client of the DC-e 1.00 webservices: the one of nfelib, fed with the XML
the fiscal document already signed.

The document signs, validates against the XSD and keeps the XML before it
leaves Odoo, so the signed XML goes as is instead of being built and signed
again by the client.
"""

from nfelib.dce.bindings.v1_0.dce_v1_00 import Dce
from nfelib.dce.bindings.v1_0.evento_dce_v1_00 import EventoDce
from nfelib.dce.client.v1_0 import dce as nfelib_client
from nfelib.dce.client.v1_0.servers import Endpoint, servers
from nfelib.dce.soap.v1_0.dceautorizacao import (
    DceAutorizacaoSoap12DceAutorizacao,
)
from nfelib.dce.soap.v1_0.dcerecepcaoevento import (
    DceRecepcaoEventoSoap12DceRecepcaoEvento,
)


def qrcode_url(environment):
    """Address of the DC-e QR Code query ("1" production, "2" homologation)."""
    endpoints = "prod_endpoints" if environment == "1" else "dev_endpoints"
    return servers["AN"][endpoints][Endpoint.QRCODE]


class DceClient(nfelib_client.DceClient):
    """The nfelib DC-e client, plus the sending of a signed XML."""

    def envia_xml_documento(self, signed_xml):
        """Send the signed DC-e as is, without compression."""
        if not signed_xml:
            raise ValueError("The signed DC-e XML is empty.")
        return self.send(
            DceAutorizacaoSoap12DceAutorizacao,
            {"content": [Dce()]},
            placeholder_exp=r"<DCe[^>]*/>|<DCe[ >].*?</DCe>",
            placeholder_content=nfelib_client.XML_DECLARATION.sub("", signed_xml),
        )

    def envia_xml_evento(self, signed_xml):
        """Send a signed event as is, so the signature is not touched."""
        if not signed_xml:
            raise ValueError("The signed event XML is empty.")
        return self.send(
            DceRecepcaoEventoSoap12DceRecepcaoEvento,
            {"content": [EventoDce(versao=self.versao)]},
            placeholder_exp=r"<eventoDCe[^>]*/>|<eventoDCe.*?>.*?</eventoDCe>",
            placeholder_content=nfelib_client.XML_DECLARATION.sub("", signed_xml),
        )
