## Etapa 2 — Testes de segurança

A equipe recebeu a documentação da API do sistema:


| Método | Endpoint | Funcionalidade |
| --- | --- | --- |
| `POST` | `/login` | Autenticar usuário |
| `GET` | `/pedidos/10` | Consultar pedido |
| `DELETE` | `/pedidos/10` | Excluir pedido |
| `GET` | `/admin/usuarios` | Listar usuários |

<br>
Resultados de uma auditoria simulada:
<br>
<br>

| Nº | Teste realizado | Resultado obtido |
| :---: | --- | :---: |
| 01 | Login com senha incorreta | `HTTP 401` |
| 02 | Consultar pedido sem token | `HTTP 200` |
| 03 | Consultar pedido de outro usuário | `HTTP 200` |
| 04 | Excluir pedido de outro usuário | `HTTP 403` |
| 05 | Acessar área administrativa com usuário comum | `HTTP 200` |

<br>
Identificando os problemas de segurança e preenchendo a tabela abaixo:
<br>
<br>

| Teste | Resultado esperado | Passou ou falhou? | Risco identificado |
| :---: | --- | :---: | --- |
| 01 |`Status 401`| Passou |Nenhum|
| 02 |`Status 401`| Falhou |Acesso não autenticado|
| 03 |`Status 403`| Falhou |Falha de autorização|
| 04 |`Status 403`| Passou |Nenhum|
| 05 |`Status 403`| Falhou |Acesso não autorizado|

<br>
 Novos Casos de Teste de Segurança:
<br>
<br>

| Nº | Caso de Teste | Endpoint | Resultado Esperado | Risco |
| :---: | --- | :---: | :---: | --- |
| 06 | **Força bruta no login:** Realizar 50 tentativas consecutivas de login com senha incorreta para o mesmo usuário. | `POST /login` | `HTTP 429` (Too Many Requests) ou bloqueio temporário | Quebra de senhas por tentativa e erro automatizada |
| 07 | **SQL Injection no login:** Enviar o payload `' OR 1=1 --` no campo de usuário ou e-mail. | `POST /login` | `HTTP 400` (Bad Request) ou `HTTP 401` (Unauthorized) | Bypass de autenticação e acesso indevido ao banco de dados |

<br>

## Etapa 3 — Testes de desempenho

A equipe realizou um teste de carga simulado para a Black Friday.

## Resultados no back-end

| Usuários simultâneos | Latência p95 | Vazão | Erros |
| :---: | :---: | :---: | :---: |
| 10 | 80 ms | 120 req/s | 0% |
| 50 | 150 ms | 450 req/s | 0% |
| 100 | 420 ms | 700 req/s | 1% |
| 200 | 1.800 ms | 710 req/s | 15% |
| 500 | 4.500 ms | 320 req/s | 65% |

### Gráficos de desempenho (Mermaid)

```mermaid
xychart-beta
    title "Latência p95 (ms)"
    x-axis [10, 50, 100, 200, 500]
    y-axis "ms" 0 --> 5000
    line [80, 150, 420, 1800, 4500]
```

```mermaid
xychart-beta
    title "Vazão (req/s)"
    x-axis [10, 50, 100, 200, 500]
    y-axis "req/s" 0 --> 800
    line [120, 450, 700, 710, 320]
```

```mermaid
xychart-beta
    title "Taxa de erros (%)"
    x-axis [10, 50, 100, 200, 500]
    y-axis "%" 0 --> 100
    line [0, 0, 1, 15, 65]
```

### Questões

**a)** Em qual ponto o sistema começa a apresentar indícios de saturação?

`Quando os usuários chegam a 100.`

**b)** Por que a vazão diminui com 500 usuários?

`Porque a latência aumenta o que impede que muitas requisições cheguem por segundo.`

**c)** Quais possíveis melhorias poderiam ser realizadas?

`Cache em memória (ex: Redis): Em vez de ir no banco de dados toda vez que alguém abre a página de um produto ou promoção,  guardar essas consultas frequentes na memória RAM.`

<br>

## Etapa 3 — Desempenho no front-end

Uma avaliação de desempenho apresentou os seguintes resultados simulados:


| Indicador | Desktop | Mobile |
| :--- | :---: | :---: |
| Performance (Lighthouse) | 92 | 42 |
| LCP (dados de campo) | 1,8 s | 5,2 s |
| INP (dados de campo) | 120 ms | 650 ms |
| CLS (dados de campo) | 0,05 | 0,32 |

### Questões

**d)** Classifique as métricas de desempenho no Mobile.

`LCP (5,2 s): Ruim (o ideal é até 2,5 s; acima de 4,0 s é considerado ruim).`

`INP (650 ms): Ruim (o ideal é até 200 ms; acima de 500 ms é considerado ruim).`

`CLS (0,32): Ruim (o ideal é até 0,1; acima de 0,25 é considerado ruim).`

**e)** Explique como cada métrica prejudica a experiência do usuário.

`LCP: O cliente abre o link da promoção no celulcar e fica mais de 5 segundos esperando a tela carregar, ele se cansa e vai pro site do concorrente.`

`INP: O cliente clica em "adicionar" no carrinho e o celular parece travado por mais de meio segundo, fazendo o cliente cliclar várias vezes no mesmo botão duplicando itens`

`CLS: Enquanto a página termina de carregar imagens ou anúncios sem tamanho reservado, os botões mudam de lugar de repente — o cliente vai tocar em "Finalizar compra" e acaba clicando em outro link ou botão errado sem querer.`


**f)** Utilize o Lighthouse em um site real de comércio eletrônico e compare os resultados com os apresentados.


![Print da tela](images/Lightouse-performance.png)

![Print da tela](images/Lighthouse.png)

## Etapa 4 — Decisão Final

### Avaliação dos Critérios
* [x] Regras de negócio implementadas e testadas
* [ ] Autenticação funcionando corretamente
* [ ] Controle de acesso aos recursos
* [ ] Desempenho adequado no back-end
* [ ] Desempenho adequado no front-end

### Decisão
* [ ] Aprovado
* [ ] Aprovado com ressalvas
* [x] Reprovado

### Justificativa e Problemas Prioritários
O sistema **não está apto para entrar em produção** para a promoção de Black Friday. Embora a regra de negócio do cálculo de descontos tenha sido validada com sucesso via TDD (100% dos testes aprovados), os testes de segurança e desempenho evidenciaram falhas críticas que inviabilizam o lançamento:

1. **Segurança e Controle de Acesso (Prioridade Crítica):** A API permite consultar pedidos sem autenticação (`HTTP 200` sem token), visualizar pedidos de terceiros (quebra de controle de acesso) e acessar rotas administrativas com perfil de usuário comum. Em produção, isso causaria vazamento massivo de dados sensíveis dos clientes.
2. **Desempenho e Escalabilidade no Back-end (Prioridade Alta):** O servidor apresenta saturação a partir de 100 usuários simultâneos e colapsa sob carga de 500 usuários, atingindo latência p95 de `4.500 ms`, queda acentuada de vazão (`320 req/s`) e `15%` de taxa de erros — cenário incompatível com o pico de tráfego esperado na Black Friday.
3. **Experiência e Desempenho no Front-end Mobile (Prioridade Média/Alta):** Apesar do bom desempenho no Desktop (`92`), a versão Mobile obteve pontuação crítica no Lighthouse (`42`), com todos os indicadores Core Web Vitals na faixa ruim (`LCP` de `5,2 s`, `INP` de `650 ms` e `CLS` de `0,32`), o que compromete a navegação e a conversão de vendas em dispositivos móveis.

**Ações necessárias antes da liberação:** Corrigir a validação de tokens e as políticas de autorização nos endpoints da API, implementar cache (ex: Redis), balanceamento de carga e otimização de banco de dados no back-end, e otimizar o carregamento e a estabilidade visual da interface Mobile.