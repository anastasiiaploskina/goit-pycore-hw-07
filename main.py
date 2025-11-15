from classes import AddressBook
from handlers import (
    parse_input,
    add_contact,
    change_number,
    show_phone,
    show_all_contacts,
    get_help, add_birthday,
    show_birthday,
    birthdays
)


# Operate the whole program, store all contacts, ask for an input,
# match commands to execute them


def main():
    book = AddressBook()
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        match command:

            case "close" | "exit":
                print("Goodbye!")
                break

            case "hello":
                print("How can I help you?")

            case "add":
                print(add_contact(args, book))

            case "change":
                print(change_number(args, book))

            case "phone":
                print(show_phone(args, book))

            case "all":
                print(show_all_contacts(book))

            case "add-birthday":
                print(add_birthday(args, book))

            case "show-birthday":
                print(show_birthday(args, book))

            case "birthdays":
                print(birthdays(args, book))

            case "help":
                print(get_help())

            case _:
                print("Invalid command.")


if __name__ == "__main__":
    main()
