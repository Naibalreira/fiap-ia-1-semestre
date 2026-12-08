# FIAP · Tecnologia em Inteligência Artificial · 1º semestre

Trabalhos e checkpoints do meu primeiro semestre na graduação tecnológica em IA da FIAP (turma 1TIAPR-2026). Estão organizados por disciplina, do Python básico até machine learning, sistemas embarcados, nuvem e segurança.

> O projeto integrador do semestre, a Global Solution **Zela**, tem um repositório próprio: [zela-gs-fiap](https://github.com/Naibalreira/zela-gs-fiap).

## 📚 Conteúdo

| Pasta | Disciplina | O que tem |
| --- | --- | --- |
| [`01-python`](01-python) | Programação em Python | CP1: exercícios de condicionais e listas · CP3: jogo da velha no terminal |
| [`02-machine-learning`](02-machine-learning) | Machine Learning & Modelling · Statistical Computing | Perceptron implementado do zero (com e sem viés) · classificação do dataset Iris com KNN |
| [`03-sistemas-embarcados-esp32`](03-sistemas-embarcados-esp32) | AI Computer Systems & Sensors · Cyber Security | ESP32 simulado no Wokwi com PlatformIO: registro de operação de máquinas com LED e o NetGuard, que verifica domínio e IP com botão e LEDs |
| [`04-cloud-aws`](04-cloud-aws) | Plataformas e Serviços Cognitivos | Cotação de EC2 em São Paulo e N. Virgínia · relatório de provisionamento de máquina virtual no AWS Academy |
| [`05-cyber-security`](05-cyber-security) | Cognitive Cyber Security | Análise do vazamento da Equifax (2017) com o modelo Cyber Kill Chain |

Também é deste semestre o meu **gerenciador de tarefas em Python** (CP2), que tem repositório próprio: [gerenciador-de-tarefas-python](https://github.com/Naibalreira/gerenciador-de-tarefas-python).

## 🧠 Destaques

**Perceptron do zero (CP1 e CP2):** a porta lógica AND é aplicada a um caso de negócio (liberar uma oferta só para o cliente com pagamento em dia **e** alto engajamento). O neurônio é treinado sem bibliotecas, com função degrau, com e sem viés, e o notebook compara os resultados época a época.

**KNN no dataset Iris (CP2):** análise estatística exploratória e classificação das espécies com `scikit-learn`, incluindo separação treino/teste e avaliação do modelo.

**NetGuard no ESP32 (CP2):** ao apertar o botão, o usuário informa um IP pela serial. O ESP32 compara esse IP com o de referência do domínio e acende o LED azul (IP confere) ou o vermelho (possível desvio de DNS).

## ▶️ Como executar

- **Python:** `python 01-python/cp3_jogo_da_velha.py`
- **Notebooks:** abra os `.ipynb` no Jupyter, VS Code ou Google Colab.
- **ESP32:** abra a pasta do projeto no VS Code com as extensões PlatformIO e Wokwi e rode a simulação (`diagram.json` + `wokwi.toml`).

## 🛠️ Tecnologias

Python · Jupyter · pandas · scikit-learn · matplotlib · C++ (Arduino) · ESP32 · PlatformIO · Wokwi · AWS (EC2) · Cyber Kill Chain

---

Portfólio de **Naiara Sousa Soares** · [LinkedIn](https://www.linkedin.com/in/naiara-soares-60a165330)
