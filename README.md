# Análise Empírica de Algoritmos de Ordenação

Este repositório contém a implementação e a análise de desempenho empírico de três algoritmos de ordenação.
O projeto foi desenvolvido como parte da disciplina de **Fundamentos de Teoria da Computação e Análise de Algoritmos** do curso de Engenharia de Software da PUC-Campinas.

## 🎯 Objetivo
O objetivo principal deste estudo é comparar experimentalmente o tempo de execução e o esforço computacional (quantidade de trocas e movimentações físicas na memória) de diferentes métodos de ordenação, validando na prática as suas respectivas complexidades teóricas (Notação Big O).

## 🛠️ Algoritmos Analisados
Para garantir uma comparação rica e com comportamentos assintóticos distintos no pior caso, o trio de algoritmos escolhido foi:

* **Bubble Sort:** Algoritmo educacional que "borbulha" os maiores elementos para o final do vetor realizando trocas adjacentes. Possui complexidade teórica de tempo `O(n²)` no pior caso e caso médio, sendo extremamente custoso para grandes volumes de dados.
* **Merge Sort:** Algoritmo eficiente baseado no paradigma de Divisão e Conquista. Ele divide a estrutura pela metade recursivamente e depois intercala (merge) as partes já ordenadas. Garante uma complexidade confiável de `O(n log n)` em todos os cenários.
* **Quick Sort:** Algoritmo amplamente utilizado na indústria, também baseado em Divisão e Conquista. Ele seleciona um elemento como "pivô" e particiona os demais elementos ao seu redor. Possui um tempo médio excelente de `O(n log n)`, embora seu pior caso teórico possa degradar para `O(n²)`.

## 🧪 Metodologia de Testes
A bateria de testes automatizados contida neste repositório foi estruturada da seguinte forma:
1.  **Cenários de Dados:** Vetores preenchidos aleatoriamente com **1.000**, **10.000** e **100.000** elementos. O exato mesmo vetor base é fornecido aos três algoritmos em cada bateria para garantir justiça no comparativo.
2.  **Execuções e Métricas:** Cada algoritmo é executado 3 vezes para cada tamanho de vetor. O script calcula automaticamente o **Tempo Médio** e o **Desvio Padrão**.
3.  **Contagem de Esforço:** Além do tempo em segundos, o script possui contadores internos que registram o número de trocas e movimentações de variáveis.
4.  **Trava de Segurança (Timeout):** Uma limitação interrompe a execução caso um algoritmo ultrapasse 5 minutos (300 segundos) operando o mesmo vetor, prevenindo o travamento prolongado da máquina.

## 🚀 Como executar localmente:
1. Python 3.x instalado em sua máquina.
2. Instale as bibliotecas necessárias para a geração dos gráficos analíticos:
   ```bash
   pip install matplotlib numpy
3. Execute o script principal:
    ```bash
   python nome_do_arquivo.py
4. Os resultados das baterias de testes serão impressos diretamente no terminal, seguidos pela abertura automática de uma janela contendo os gráficos comparativos gerados pelo Matplotlib.
