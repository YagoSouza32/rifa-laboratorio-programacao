# Sistema de Rifa em Python

## Proposta do Projeto
Este projeto consiste no desenvolvimento de uma aplicação em Python para gerenciamento de uma rifa, executada por meio de um menu interativo no terminal. O sistema foi criado com o objetivo de aplicar, de forma prática, os conceitos estudados na disciplina de Laboratório de Programação, utilizando estruturas fundamentais da linguagem Python, como listas, dicionários e arquivos JSON.

O tema escolhido foi um **sistema de rifa**, no qual números são vendidos para participantes e, ao final, é realizado um sorteio para definir o ganhador.


## Objetivo do Trabalho
O objetivo deste trabalho é desenvolver uma aplicação Python baseada no conceito de **CRUD (Create, Read, Update, Delete)**, utilizando listas, dicionários e arquivo JSON como forma de armazenamento persistente.  O programa deve funcionar por meio de um menu interativo no terminal e gerenciar dados de acordo com um tema escolhido livremente pelo aluno, permitindo a criação, consulta, exclusão e manipulação das informações cadastradas.


## Descrição do Funcionamento do Sistema
O sistema de rifa trabalha com números de **01 a 50**, sendo que cada número pode ser comprado por um participante. As informações são armazenadas em um arquivo JSON, garantindo a persistência dos dados após o encerramento do programa.  

Cada número da rifa é representado por um dicionário contendo:
* O número da rifa
* O nome do comprador (ou `null` quando o número está disponível)

As funcionalidades disponíveis no sistema são: 
*  **Criar nova compra (Create):** permite cadastrar um comprador e escolher um número disponível da rifa.
*  **Listar números comprados (Read):** exibe todos os números já vendidos e seus respectivos compradores.
*  **Pesquisar números por nome (Read):** permite consultar todos os números comprados por uma determinada pessoa.
*  **Excluir uma compra (Delete):** remove a compra de um número específico, tornando-o disponível novamente.
*  **Sortear número:** realiza um sorteio aleatório entre os números comprados, exibindo o número sorteado e o ganhador.
*  **Reiniciar rifa:** remove todas as compras registradas, reiniciando a rifa para um novo uso.
*  **Sair do sistema:** encerra a aplicação.

Todas as interações são realizadas por meio de um menu no terminal, dada a complexidade baixa do projeto.  

## Identificação
| Campo       | Informação |
|-------------|------------|
| Disciplina  | LPR002 – Laboratório de Programação |
| Curso       | Tecnologia em Análise e Desenvolvimento de Sistemas |
| Instituição | IFBA – Campus Eunápolis |
| Aluno       | Yago Souza Santos |
| Professor   | Fábio Oliveira Silva |