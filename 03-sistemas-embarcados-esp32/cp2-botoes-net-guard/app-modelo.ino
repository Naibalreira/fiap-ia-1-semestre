#include <Arduino.h>

//definição dos pins

#define LED_PIN_VRM 26
#define LED_PIN_AZL 23
#define BTN_PIN 21

//Escolha dos IPs de referência e domínio para validação

const String IP_referencia = "200.144.235.134";
const String Dominio = "usp.br";

// Variáveis globais
// Variável para armazenar o estado de espera do IP
bool aguardandoIP = false;
String IPInformado = "";

// Função de configuração inicial

void setup () {
    Serial.begin (115200);

    pinMode(LED_PIN_VRM, OUTPUT); // Configura o pino do LED vermelho como saída
    pinMode(LED_PIN_AZL, OUTPUT); // Configura o pino do LED azul como saída
    pinMode(BTN_PIN, INPUT_PULLUP); // Configura o pino do botão como entrada com resistor pull-up interno
    Serial.println("--- SISTEMA NETGUARD INICIADO ---"); // Mensagem de inicialização
    Serial.println("Pressione o botão para começar uma verificação de IP: "); // Mensagem de instrução
}


// Função principal do loop

void loop() {

  if (digitalRead(BTN_PIN) == LOW) { // Botão pressionado
    aguardandoIP = true; 
    IPInformado = ""; // limpa qualquer resto de leitura anterior
    digitalWrite(LED_PIN_AZL, LOW); // Desliga o LED azul
    digitalWrite(LED_PIN_VRM, LOW); // Desliga o LED vermelho
    Serial.println("Por favor, verifique o ip indicado: "); // Mensagem de instrução
    delay(500); // Debounce do botão
  }

  if (aguardandoIP && Serial.available() > 0) { // Verifica se há dados disponíveis na porta serial
    char c = Serial.read(); // Lê o caractere da porta serial

    if (c == '\n' || c == '\r') { // Enter
      if (IPInformado.length() > 0) { // evita disparar com linha vazia
        IPInformado.trim(); // Remove espaços em branco no início e no final da string
        aguardandoIP = false; // Sai do modo de espera

        if (IPInformado == IP_referencia) {
          digitalWrite(LED_PIN_AZL, HIGH); // Acende o LED azul
          digitalWrite(LED_PIN_VRM, LOW); // Desliga o LED vermelho
          Serial.println(); // Pula uma linha para melhor visualização
          Serial.println("Resultado: validação sucesso! (IP Correto)"); // Mensagem de sucesso
        } else {
          digitalWrite(LED_PIN_VRM, HIGH); // Acende o LED vermelho
          digitalWrite(LED_PIN_AZL, LOW); // Desliga o LED azul
          Serial.println(); // Pula uma linha para melhor visualização
          Serial.println("Resultado: Seu IP está diferente do esperado!");// Mensagem de erro
        }
      }
    }
    else if (c == 8 || c == 127) { // Backspace ou Delete
      if (IPInformado.length() > 0) {
        IPInformado.remove(IPInformado.length() - 1); // remove o último caractere da string
      }
    }
    else { // Qualquer outro caractere digitado
      IPInformado += c;
    }
  }

}