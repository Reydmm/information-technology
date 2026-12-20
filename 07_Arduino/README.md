# Arduino: обратный отсчёт от 5 до 0

## Онлайн-проект Wokwi

[Открыть готовую симуляцию Arduino UNO в Wokwi](https://wokwi.com/projects/483970309234092033)

Проект показывает обратный отсчёт от 5 до 0 в Serial Monitor.

## Запуск
1. Откройте ссылку на проект Wokwi выше.
2. Нажмите зелёную кнопку запуска ▶.
3. Откройте Serial Monitor.
4. Убедитесь, что числа выводятся от 5 до 0 с интервалом примерно 1 секунда.

## Подключение
Используется Arduino UNO. Дополнительные компоненты не требуются: результат выводится в Serial Monitor.

## Исходный код
Файл программы: [Countdown_5_to_0.ino](./Countdown_5_to_0.ino).

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  for (int i = 5; i >= 0; i--) {
    Serial.println(i);
    delay(1000);
  }
  delay(2000);
}
```

## Схема
Файл конфигурации платы: [diagram.json](./diagram.json).
