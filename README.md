# 🦅 Black-Harpia

> Ferramenta educacional em Python para estudo de conexões reversas e infraestrutura C2 (Command & Control), com suporte a múltiplos agentes conectados simultaneamente.

## Atenção

Este projeto tem fins **exclusivamente educacionais**.  
Não deve ser utilizado em redes ou sistemas sem a devida **autorização legal e explícita**.  
O autor **não se responsabiliza por qualquer uso indevido** do código aqui presente.

---

## Objetivo

O Black-Harpia foi criado como um estudo técnico sobre:
- Conexões reversas utilizando sockets TCP.
- Multiplexação de múltiplos clientes conectados a um mesmo servidor.
- Comunicação em tempo real entre cliente e servidor.
- Conceitos de infraestrutura C2, comuns em testes de intrusão e simulações de Red Team.

---

## Público-alvo

- Estudantes e entusiastas de segurança ofensiva.
- Desenvolvedores curiosos sobre o funcionamento interno de ferramentas de C2.
- Pessoas que desejam entender como uma reverse shell é construída do zero, de forma ética e educativa.

---

## Como funciona

O servidor escuta conexões de agentes (clientes) que se conectam automaticamente (reverse connection).  
O operador pode:
- Ver os agentes conectados.
- Selecionar um agente para interagir.
- Enviar comandos e receber as respostas.

Esquema de funcionamento:

![schema](./docs/images/black_harpia.schema.png)

---

## 🎯 Exemplos

### 1. Executando o Servidor

```bash
> python3 black_harpia.py
```
<br/>

Listagem de agentes conectados:
```bash
> clients
```
![image_1](./docs/images/black_harpia_1.png)

Seleção de um agente:
```bash
> select-client 2
```
![image_2](./docs/images/black_harpia_2.png)

Execução de comandos (windows):
```bash
> systeminfo
```
![image_3](./docs/images/black_harpia_3.png)

Execução de comandos (windows):
```bash
> dir # ou ls
```
![image_4](./docs/images/black_harpia_4.png)


## ⚙️ Tecnologias Utilizadas

- **Python 3**
- `socket`
- `threading`
- `CLI`

---