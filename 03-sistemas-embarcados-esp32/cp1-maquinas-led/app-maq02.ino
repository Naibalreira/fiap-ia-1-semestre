#include <Arduino.h>

#define LED_PIN 2
const char* nomeMaquina = "MAQ02";

void setup() {
  Serial.begin(115200);
  Serial.println("Nome,Situacao");
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
}

void loop() {
  // Sequencia de sucessos
  for (int i = 0; i < 4; i++) {
    digitalWrite(LED_PIN, LOW);      // LED apagado = sem falha
    Serial.print(nomeMaquina);
    Serial.println(",SUCESSO");
    delay(800);                      // 2a execucao: tempo diferente (800ms)
  }

  // Ocorrencia de falha
  digitalWrite(LED_PIN, HIGH);       // LED aceso = falha
  Serial.print(nomeMaquina);
  Serial.println(",FALHA");
  delay(800);                        // 2a execucao: tempo diferente (800ms)
}
