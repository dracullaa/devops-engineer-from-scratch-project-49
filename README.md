# Brain Games

Набор консольных игр на Python: нужно ответить на вопрос за три правильных ответа подряд. Один неверный ответ завершает игру. Проект написан в рамках обучения на Hexlet.

### Hexlet tests and linter status:
[![Actions Status](https://github.com/dracullaa/devops-engineer-from-scratch-project-49/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/dracullaa/devops-engineer-from-scratch-project-49/actions)

## Игры

| Команда | Что нужно сделать |
|---|---|
| `brain-games` | Приветствие, игра не запускается |
| `brain-even` | Ответить `yes`, если число чётное, иначе `no` |
| `brain-calc` | Вычислить результат выражения |
| `brain-gcd` | Найти наибольший общий делитель двух чисел |
| `brain-progression` | Найти пропущенное число в арифметической прогрессии |
| `brain-prime` | Ответить `yes`, если число простое, иначе `no` |

## Требования

- Python 3.x (версия указана в `.python-version`)
- [uv](https://docs.astral.sh/uv/)
- make

## Установка

```bash
git clone https://github.com/dracullaa/devops-engineer-from-scratch-project-49.git
cd devops-engineer-from-scratch-project-49
make install
```

Запуск без установки пакета:

```bash
make brain-games
make brain-even
```

Установка пакета как утилиты:

```bash
make build
make package-install
```

После этого команды доступны из любой папки, например `brain-even`. Чтобы обновить уже установленный пакет, используйте `make package-reinstall`.

## Линтер

```bash
make lint
```

## Демонстрация

### Brain Even
[![Brain Even](https://asciinema.org/a/YOUR_EVEN_ID.svg)](https://asciinema.org/a/YOUR_EVEN_ID)

### Brain Calc
[![Brain Calc](https://asciinema.org/a/YOUR_CALC_ID.svg)](https://asciinema.org/a/YOUR_CALC_ID)

### Brain GCD
[![Brain GCD](https://asciinema.org/a/YOUR_GCD_ID.svg)](https://asciinema.org/a/YOUR_GCD_ID)

### Brain Progression
[![Brain Progression](https://asciinema.org/a/YOUR_PROGRESSION_ID.svg)](https://asciinema.org/a/YOUR_PROGRESSION_ID)

### Brain Prime
[![Brain Prime](https://asciinema.org/a/YOUR_PRIME_ID.svg)](https://asciinema.org/a/YOUR_PRIME_ID)