# Auto House — Minecraft

Python-скрипт для автоматического строительства дома в Minecraft.

## Скачать

[**Скачать последнюю версию**](../../releases/latest)

Скачайте `AutoHouse.exe` из последнего релиза GitHub и запустите его.

Для запуска готового `.exe` не требуется устанавливать Python или дополнительные библиотеки.

## Что происходит в скрипте?

- Автоматическое строительство дома
- Постройка крыши
- Установка дверей и окон
- Строительство лестницы
- Декоративные элементы фасада
- Автоматическое переключение на окно Minecraft
- Строительство дома относительно заданных координат в консоли

## Требования

- Minecraft Java Edition
- Включённые читы или права на использование команд `/fill` и `/setblock`.

## Как пользоваться

1. Запустите Minecraft и откройте свой мир.
2. Запустите `AutoHouse.exe`.
3. Введите начальные координаты в формате `X Y Z`.
4. При необходимости переключитесь на окно Minecraft(но скрипт сам это делает).
5. Дождитесь завершения строительства.

## Исходный код

Проект написан на Python и разделён на отдельные модули.

| Файл                 | Описание                       |
| -------------------- | ------------------------------ |
| `main.py`            | Главный файл программы         |
| `house.py`           | Строительство дома             |
| `roof.py`            | Строительство крыши            |
| `door.py`            | Установка дверей               |
| `window.py`          | Установка окон                 |
| `ladder.py`          | Строительство лестницы         |
| `front.py`           | Декоративные элементы фасада   |
| `other.py`           | Ввод данных и автоматизация    |
| `alttabminecraft.py` | Переключение на окно Minecraft |

## Запуск из исходного кода

Клонируйте репозиторий:

```bash
git clone <repository-url>
cd autohouse-script-minecraft
```

Установите зависимости:

```bash
python -m pip install -r requirements.txt
```

Запустите программу:

```bash
python -m auto_house.main
```

---

**Создано на Python.**

---

# Auto House — Minecraft

A Python script for automatically building a house in Minecraft.

## Download

[**Download the latest version**](../../releases/latest)

Download `AutoHouse.exe` from the latest GitHub release and run it.

Python or additional libraries are not required to run the executable.

## What does the script do?

- Automatically builds a house
- Constructs the roof
- Places doors and windows
- Builds ladders
- Adds decorative facade elements
- Automatically switches to the Minecraft window
- Builds a house based on coordinates entered in the console

## Requirements

- Minecraft Java Edition
- Cheats enabled or sufficient permissions to use the `/fill` and `/setblock` commands.

## How to use

1. Launch Minecraft and open your world.
2. Run `AutoHouse.exe`.
3. Enter the starting coordinates in `X Y Z` format.
4. Switch to the Minecraft window if necessary (the script does this automatically).
5. Wait for the construction process to finish.

## Source Code

The project is written in Python and divided into separate modules.

| File | Description |
|---|---|
| `main.py` | Main program file |
| `house.py` | House construction |
| `roof.py` | Roof construction |
| `door.py` | Door placement |
| `window.py` | Window placement |
| `ladder.py` | Ladder construction |
| `front.py` | Decorative facade elements |
| `other.py` | Input