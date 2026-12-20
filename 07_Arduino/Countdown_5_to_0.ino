// Учебный проект ОИТ: вывод чисел от 5 до 0
// Arduino UNO. Дополнительные детали не требуются.

void setup() {
  Serial.begin(9600);       // Запускаем монитор порта
}

void loop() {
  for (int number = 5; number >= 0; number--) {
    Serial.println(number); // Выводим число
    delay(1000);             // Пауза 1 секунда
  }

  delay(2000);               // Пауза перед повтором
}
