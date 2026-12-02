# Domínio oficial: sersagi.org.br

## Situação (verificado em 02/12/2026 via RDAP do registro.br)

- `sersagi.org.br` **já está registrado no CNPJ da S.E.R. Sagi** (57.469.575/0001-75)
  — titular: S.E.R. SAGI; contato administrativo/técnico: Marco Antônio Gomes Nogueira
  (`magnogueira58@gmail.com`). Registro desde 18/03/2026, **pago até 18/03/2033**.
- Hoje a zona está no DNS do próprio Registro.br (`a.auto.dns.br` / `b.auto.dns.br`)
  e **sem nenhum registro** — o domínio está parado, não resolve.
- Zona é **DNSSEC assinada** (`ds ok`). O GitHub Pages suporta DNSSEC — não precisa desligar.
- `institutosersagi.org.br` e `.com.br` estão livres (não usados).

## O que falta (depende do login no registro.br)

Só o DNS. Nada a comprar.

1. https://registro.br → **Acessar conta** (conta do Marco Antônio / CNPJ do Instituto)
2. `sersagi.org.br` → aba **DNS** → **Editar zona** (editor de zona em texto)
3. Colar as linhas abaixo (substituindo a zona vazia):

```
sersagi.org.br.       3600 IN A     185.199.108.153
sersagi.org.br.       3600 IN A     185.199.109.153
sersagi.org.br.       3600 IN A     185.199.110.153
sersagi.org.br.       3600 IN A     185.199.111.153
www.sersagi.org.br.   3600 IN CNAME bimbord.github.io.
```

4. Salvar e esperar a propagação (registro.br propaga em minutos; TTL 3600).
5. Conferir: `curl -sS "https://dns.google/resolve?name=sersagi.org.br&type=A"` → 4 IPs 185.199.1xx.153

## Depois do DNS (parte do Hermes)

6. Commitar arquivo `CNAME` na raiz do repo com o conteúdo `sersagi.org.br`
   (só **depois** do DNS ativo — com o CNAME no repo e o DNS vazio, o
   `bimbord.github.io/projeto_ser_sagi` passa a redirecionar para um domínio
   que não resolve e o site fica fora do ar).
7. GitHub → Settings → Pages → Custom domain = `sersagi.org.br` → **Enforce HTTPS**
   (o certificado é emitido automaticamente pelo GitHub em minutos).
8. Atualizar canonical/Open Graph e JSON-LD de `https://bimbord.github.io/projeto_ser_sagi/`
   para `https://sersagi.org.br/` em todas as páginas.
9. Opcional (grátis): custom domain do R2 → `media.sersagi.org.br` (CNAME
   `media` → host do bucket), e aí trocar as URLs das mídias.

## IPs do GitHub Pages (conferidos em 02/12/2026)

`bimbord.github.io` resolve para 185.199.108.153, .109.153, .110.153, .111.153.
