Na empresa (aba Fiscal, NFGas), escolha o ambiente da NFGas (homologação ou
produção).

A empresa precisa de CNPJ, inscrição estadual, estado, município, certificado
digital e o processador de documentos eletrônicos "Odoo Community". Crie também
uma série para o tipo de documento 76 (Nota Fiscal Eletrônica do Gás - NFGas).

A SVRS é o único autorizador publicado na página de serviços do Portal NFGas
(`https://dfe-portal.svrs.rs.gov.br/NFGAS/Servicos`); os endereços de
homologação e produção vêm da `nfelib` (`nfelib/nfgas/client/v1_0/servers.py`).
