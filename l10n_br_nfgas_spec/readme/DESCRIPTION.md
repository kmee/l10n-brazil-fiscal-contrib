Modelos abstratos da Nota Fiscal Eletrônica do Gás (`NFGas`, `modelo 76`),
gerados a partir dos esquemas XSD oficiais do Portal NFGas (SVRS).

O módulo não emite a NFGas: é a base do `l10n_br_nfgas`, que injeta estes mixins
no documento fiscal (`l10n_br_fiscal.document`) e nas suas linhas, no mesmo
desenho do `l10n_br_nf3e_spec`.

## Esquemas e bindings

Os esquemas XSD e os bindings Python vêm da biblioteca
[nfelib](https://github.com/akretion/nfelib) (`nfelib/nfgas/schemas/v1_0` e
`nfelib.nfgas.bindings.v1_0`), que passou a trazer a NFGas. O módulo não guarda
mais cópia deles.

O pacote em uso é o `PL_NFGas_NT2026.004 RTC_1.02` (leiaute 1.00 do MOC NFGas
1.00g com a NT 2026.004 RTC v1.02), publicado em 02/12/2026 na página de
documentos do Portal NFGas (`https://dfe-portal.svrs.rs.gov.br/NFGAS/Documentos`),
com produção em 14/12/2026. Em relação ao 1.01 ele acrescenta o grupo `gTribSN`
(IBS e CBS do Simples Nacional) no item e nos totais. Os dados do pacote ficam
no `nfelib/nfgas/bindings/v1_0/__init__.py`.

Nos bindings, a tag `imposto/TxReg` é o atributo `txReg`, porque o grupo tem uma
classe aninhada com o mesmo nome (a tag no XML não muda).

## Modelos (`models/v1_0`)

Gerados pelo [xsdata-odoo](https://github.com/akretion/xsdata-odoo) 1.2.2 a
partir do esquema raiz:

```bash
export XSDATA_SCHEMA=nfgas
export XSDATA_VERSION=10
export XSDATA_LANG="portuguese"
export XSDATA_CURRENCY_FIELD=brl_currency_id
export XSDATA_SCHEMA_NOTE="PL_NFGas_NT2026.004_RTC_1.02"
export XSDATA_HEADER=$'Copyright 2026 KMEE\nLicense AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).'

# na raiz de um clone da nfelib
xsdata generate nfelib/nfgas/schemas/v1_0/nfgas_v1.00.xsd \
  --package nfelib.nfgas.odoo.v1_0 \
  --output=odoo
```

O `nfgas_v1_00.py` sai vazio (o esquema raiz só declara o elemento `NFGas`) e não
entra no módulo. As duas tags `competApur` (tipo `xs:gYearMonth`) ficam de fora,
porque o gerador ainda não mapeia esse tipo. O campo `nfgas10_TxReg` mantém o
nome da tag: o gerador o escreve como `nfgas10_txReg`, e o nome foi restaurado
para não renomear o campo.

## Prefixo dos campos

Cada campo leva o prefixo do esquema e de dois dígitos da versão: `nfgas10_`.
Uma revisão menor do leiaute usa os mesmos campos; uma versão maior teria campos
e tabelas novos.
