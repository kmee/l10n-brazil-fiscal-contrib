Este módulo traz os modelos abstratos da Declaração de Conteúdo Eletrônica
(`DC-e`, `modelo 99`, leiaute 1.00).

Ele não emite a DC-e: é a base do `l10n_br_dce`, que empilha estes modelos no
documento fiscal (`l10n_br_fiscal.document`), no mesmo desenho dos módulos
`l10n_br_mdfe_spec`, `l10n_br_cte_spec` e `l10n_br_bpe_spec`.

## Esquemas e bindings

Os esquemas XSD e os bindings Python vêm da biblioteca
[nfelib](https://github.com/akretion/nfelib) (`nfelib/dce/schemas/v1_0` e
`nfelib.dce.bindings.v1_0`), que passou a trazer a DC-e. O módulo não guarda
mais cópia deles.

O pacote de esquemas é o "Schemas NT 2024.001" do Portal DC-e (SVRS),
`PL_DCe_v1.00a_NT2024.001v1.00.zip`, publicado em 08/10/2024
(https://dfe-portal.svrs.rs.gov.br/DCE/Documentos). Os dados do pacote em uso
(nota técnica, publicação e entrada em produção) ficam no
`nfelib/dce/bindings/v1_0/__init__.py`.

Nos bindings, as tags `Fisco`, `Marketplace` e `Transportadora` do grupo
`infDCe` são os atributos `fisco`, `marketplace` e `transportadora`, porque o
campo e a classe aninhada teriam o mesmo nome (a tag no XML não muda).

## Modelos

Os arquivos de `models/v1_0` foram gerados pelo
[xsdata-odoo](https://github.com/akretion/xsdata-odoo) 1.2.2 a partir do
esquema raiz `dce_v1.00.xsd`:

```bash
export XSDATA_SCHEMA=dce
export XSDATA_VERSION=10
export XSDATA_LANG="portuguese"
export XSDATA_CURRENCY_FIELD=brl_currency_id
export XSDATA_SCHEMA_NOTE="PL_DCe_v1.00a_NT2024.001v1.00"
export XSDATA_HEADER=$'Copyright 2026 KMEE\nLicense AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).'

# na raiz de um clone da nfelib
xsdata generate nfelib/dce/schemas/v1_0/dce_v1.00.xsd \
  --package nfelib.dce.odoo.v1_0 \
  --output=odoo
```

O arquivo `dce_v1_00.py` sai vazio (o esquema raiz só declara o elemento `DCe`)
e não entra no módulo. O atributo `xCampo` dos grupos `obsEmit`, `obsFisco`,
`obsMarketplace` e `obsECT` não tem tipo no esquema (`anySimpleType`) e o
gerador não o mapeia.

## Prefixo dos campos

Cada campo leva o prefixo do esquema e de dois dígitos da versão: `dce10_`.
Uma revisão menor do leiaute usa os mesmos campos; uma versão maior teria campos
e tabelas novos.
