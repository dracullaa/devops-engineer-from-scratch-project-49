from brain_games.cli import welcome_user


def main():
    name = welcome_user()
    print(f"Goodbye, {name}!")


if __name__ == "__main__":
    main()