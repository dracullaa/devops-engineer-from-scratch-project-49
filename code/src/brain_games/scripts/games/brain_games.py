# Импортируем приветствие из cli.py
from brain_games.cli import welcome_user
# Импортируем запуск игры (если brain_games.py лежит в scripts/, путь будет таким)
from brain_games.scripts.games.brain_even import play as play_even 

def main():
    # 1. Получаем имя через cli
    name = welcome_user()
    
    # 2. Запускаем игру через engine (который вызывается внутри play_even)
    play_even(name)

if __name__ == '__main__':
    main()