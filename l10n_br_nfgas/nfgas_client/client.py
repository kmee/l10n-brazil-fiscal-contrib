# Copyright 2026 KMEE
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
"""Client of the NFGas 1.00 webservices: the one of nfelib, fed with the XML
the fiscal document already signed.

The document signs, validates against the XSD and keeps the XML before it
leaves Odoo, so the signed XML goes as is instead of being built and signed
again by the client.
"""

import base64
import gzip

from nfelib.nfgas.bindings.v1_0.evento_nfgas_v1_00 import EventoNfgas
from nfelib.nfgas.client.v1_0 import nfgas as nfelib_client
from nfelib.nfgas.client.v1_0.servers import Endpoint, servers
from nfelib.nfgas.soap.v1_0.nfgasrecepcao import (
    NfgasRecepcaoSoap12NfgasRecepcao,
)
from nfelib.nfgas.soap.v1_0.nfgasrecepcaoevento import (
    NfgasRecepcaoEventoSoap12NfgasRecepcaoEvento,
)


def qrcode_url(environment):
    """Address of the NFGas QR Code query ("1" production, "2" homologation)."""
    endpoints = "prod_endpoints" if environment == "1" else "dev_endpoints"
    return servers["SVRS"][endpoints][Endpoint.QRCODE]


class NfgasClient(nfelib_client.NfgasClient):
    """The nfelib NFGas client, plus the sending of a signed XML."""

    def envia_xml_documento(self, signed_xml):
        """Send the signed NFGas, gzipped and base64 encoded."""
        if not signed_xml:
            raise ValueError("The signed NFGas XML is empty.")
        xml = nfelib_client.XML_DECLARATION.sub("", signed_xml)
        value = base64.b64encode(gzip.compress(xml.encode("utf-8"))).decode()
        return self.send(NfgasRecepcaoSoap12NfgasRecepcao, {"value": value})

    def envia_xml_evento(self, signed_xml):
        """Send a signed event as is, so the signature is not touched."""
        if not signed_xml:
            raise ValueError("The signed event XML is empty.")
        return self.send(
            NfgasRecepcaoEventoSoap12NfgasRecepcaoEvento,
            {"content": [EventoNfgas(versao=self.versao)]},
            placeholder_exp=r"<eventoNFGas[^>]*/>|<eventoNFGas.*?>.*?</eventoNFGas>",
            placeholder_content=nfelib_client.XML_DECLARATION.sub("", signed_xml),
        )
