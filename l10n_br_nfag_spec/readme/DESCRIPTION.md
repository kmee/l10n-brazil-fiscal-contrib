Modelos abstratos da Nota Fiscal de Água e Saneamento Eletrônica (`NFAg`,
`modelo 75`), gerados a partir dos esquemas XSD oficiais publicados no Portal
NFAg da SVRS.

O módulo não emite a NFAg: é a base do `l10n_br_nfag`, que injeta estes mixins
no documento fiscal (`l10n_br_fiscal.document`) e nas suas linhas, no mesmo
desenho do `l10n_br_nf3e_spec` e dos módulos `l10n_br_nfe_spec`,
`l10n_br_cte_spec` e `l10n_br_mdfe_spec` da OCA.

## Esquemas e bindings

Os esquemas XSD e os bindings Python vêm da biblioteca
[nfelib](https://github.com/akretion/nfelib) (`nfelib/nfag/schemas/v1_0` e
`nfelib.nfag.bindings.v1_0`), que passou a trazer a NFAg. O módulo não guarda
mais cópia deles.

O pacote em uso é o `PL_NFAg_NT2026.004 RTC_1.02` (leiaute 1.00 do MOC NFAg
1.00l com a NT 2026.004 RTC v1.02), publicado em 02/12/2026 na página de
documentos do Portal NFAg (`https://dfe-portal.svrs.rs.gov.br/NFAG/Documentos`),
com produção em 14/12/2026. Em relação ao 1.01 ele acrescenta o grupo `gTribSN`
(IBS e CBS do Simples Nacional) no item e nos totais. Os dados do pacote ficam
no `nfelib/nfag/bindings/v1_0/__init__.py`.

## Geração dos modelos

Os arquivos de `models/v1_0` foram gerados pelo
[xsdata-odoo](https://github.com/akretion/xsdata-odoo) 1.2.2 a partir do
esquema raiz `nfag_v1.00.xsd` (que traz `nfagTiposBasico`, `DFeTiposBasicos` e
`tiposGeralNFAg`):

```bash
export XSDATA_SCHEMA=nfag
export XSDATA_VERSION=10
export XSDATA_LANG="portuguese"
export XSDATA_CURRENCY_FIELD=brl_currency_id
export XSDATA_SCHEMA_NOTE="PL_NFAg_NT2026.004 RTC_1.02"
export XSDATA_HEADER=$'Copyright 2026 KMEE\nLicense AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).'

# na raiz de um clone da nfelib
xsdata generate nfelib/nfag/schemas/v1_0/nfag_v1.00.xsd \
  --package nfelib.nfag.odoo.v1_0 \
  --output=odoo
```

O arquivo `nfag_v1_00.py` sai vazio (o esquema raiz só declara o elemento
`NFAg`) e não entra no módulo. As tags `competApur` (tipo `xs:gYearMonth`) ficam
de fora, porque o gerador ainda não mapeia esse tipo.

## Prefixo dos campos

Cada campo leva o prefixo do esquema e de dois dígitos da versão: `nfag10_`.
Uma revisão menor do leiaute usa os mesmos campos; uma versão maior teria
campos e tabelas novos.
