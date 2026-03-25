# 🐦 Flappy Bird — Python / Pygame

Повноцінна реалізація Flappy Bird на Python з використанням ООП та pygame.

## Структура проєкту

```
flappy_bird/
├── main.py              # Точка входу
├── game.py              # Головний клас Game (ігровий цикл, стани)
├── bird.py              # Клас Bird (фізика, анімація, колізії)
├── pipe.py              # Класи Pipe та PipeManager (труби)
├── world.py             # Класи Background та Ground (фон, земля)
├── ui.py                # Клас UI (меню, рахунок, екран смерті)
├── settings.py          # Всі константи та налаштування
├── generate_assets.py   # Генератор графіки (програмні assets)
└── assets/              # PNG-файли (генеруються автоматично)
    ├── bird_up.png
    ├── bird_mid.png
    ├── bird_down.png
    ├── pipe.png
    ├── background.png
    └── ground.png
```

## Встановлення та запуск

```bash
pip install pygame
python main.py
```

Assets генеруються автоматично при першому запуску.

## Управління

| Клавіша | Дія |
|---------|-----|
| `ПРОБІЛ` / ЛКМ | Помах крилами / Старт |
| `↑` / `W` | Помах крилами |
| `ESC` | Пауза / Меню |
| `R` | Рестарт (під час паузи) |

## Архітектура (ООП)

| Клас | Файл | Відповідальність |
|------|------|------------------|
| `Game` | game.py | Ігровий цикл, стани, координація |
| `Bird` | bird.py | Фізика пташки, анімація спрайтів |
| `Pipe` | pipe.py | Одна пара труб (рух, колізії) |
| `PipeManager` | pipe.py | Список труб, spawn, очки |
| `Background` | world.py | Статичний фон |
| `Ground` | world.py | Прокрутка землі |
| `UI` | ui.py | Меню, HUD, екран смерті |

## Стани гри

```
MENU → PLAYING → DEAD → PLAYING
                ↕
             PAUSED
```
