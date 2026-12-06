# Copyright 2026 KMEE
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
"""Client of the NFAg 1.00 webservices: the one of nfelib, fed with the XML
the fiscal document already signed.

The document signs, validates against the XSD and keeps the XML before it
leaves Odoo, so the signed XML goes as is instead of being built and signed
again by the client.
"""

import base64
import gzip

from nfelib.nfag.bindings.v1_0.evento_nfag_v1_00 import EventoNfag
from nfelib.nfag.client.v1_0 import nfag as nfelib_client
from nfelib.nfag.soap.v1_0.nfagrecepcao import (
    NfagRecepcaoSoap12NfagRecepcao,
)
from nfelib.nfag.soap.v1_0.nfagrecepcaoevento import (
    NfagRecepcaoEventoSoap12NfagRecepcaoEvento,
)


class NfagClient(nfelib_client.NfagClient):
    """The nfelib NFAg client, plus the sending of a signed XML."""

    def envia_xml_documento(self, signed_xml):
        """Send the signed NFAg, gzipped and base64 encoded."""
        if not signed_xml:
            raise ValueError("The signed NFAg XML is empty.")
        xml = nfelib_client.XML_DECLARATION.sub("", signed_xml)
        value = base64.b64encode(gzip.compress(xml.encode("utf-8"))).decode()
        return self.send(NfagRecepcaoSoap12NfagRecepcao, {"value": value})

    def envia_xml_evento(self, signed_xml):
        """Send a signed event as is, so the signature is not touched."""
        if not signed_xml:
            raise ValueError("The signed event XML is empty.")
        return self.send(
            NfagRecepcaoEventoSoap12NfagRecepcaoEvento,
            {"content": [EventoNfag(versao=self.versao)]},
            placeholder_exp=r"<eventoNFAg[^>]*/>|<eventoNFAg.*?>.*?</eventoNFAg>",
            placeholder_content=nfelib_client.XML_DECLARATION.sub("", signed_xml),
        )
