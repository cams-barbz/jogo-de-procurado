# Jogo de Procurado - GTA

## Sobre o projeto

Este projeto consiste em um jogo de texto inspirado no sistema de procurado do GTA, desenvolvido utilizando a linguagem Python.

O jogador pode escolher seu personagem e uma arma, cometer crimes, acumular dinheiro e aumentar seu nível de procurado. Conforme o número de estrelas aumenta, novas unidades de perseguição são ativadas.

Também é possível utilizar o serviço Pay 'n' Spray para zerar o nível de procurado mediante pagamento.

## Funcionalidades

- Escolha do nome do personagem.
- Seleção de armas.
- Opções de crimes com diferentes níveis de estrelas e recompensas.
- Sistema de dinheiro acumulado.
- Ativação automática da Polícia, Helicóptero e SWAT.
- Sistema de perseguição baseado no nível de procurado.
- Pay 'n' Spray para remover as estrelas.
- Condição de prisão ao atingir o nível máximo de procurado.

## Tecnologias utilizadas

- Python
- Programação Orientada a Objetos (POO)
- Git e GitHub
- Visual Studio Code

## Conceitos de POO aplicados

O projeto utiliza os seguintes conceitos:

- **Classes e objetos:** organização dos elementos do jogo.
- **Herança:** as classes Police, Helicopter e Swat herdam da classe Unit.
- **Polimorfismo:** cada unidade possui sua própria implementação do método arrive().
- **Composição:** a classe Player possui um objeto da classe Weapon.
- **Observer:** permite que as unidades sejam notificadas automaticamente quando o nível de procurado do jogador é alterado.

## Padrão de projeto Observer

O padrão Observer foi utilizado para controlar o sistema de perseguição.

A classe Player funciona como sujeito, sendo responsável por notificar os observadores sempre que o nível de procurado muda.

As classes Police, Helicopter e Swat recebem essas notificações e verificam se o nível atual permite iniciar ou encerrar uma perseguição.

## Diagrama UML

O projeto também possui um diagrama de classes UML que representa a estrutura das classes e seus relacionamentos.

Arquivo: `diagrama-uml.pdf`

## Como executar

1. Tenha o Python instalado no computador.
2. Abra a pasta do projeto no Visual Studio Code.
3. Abra o terminal.
4. Execute o comando:

```bash
python procurado_poo.py
```

5. Siga as opções apresentadas no terminal para jogar.

---

**Projeto desenvolvido para fins acadêmicos, com o objetivo de praticar Programação Orientada a Objetos e o padrão de projeto Observer.**