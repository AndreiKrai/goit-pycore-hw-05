from colorama import Fore, init
from input_error import input_error

init(autoreset=True)

def parse_input(user_input):
    """Парсить введення користувача."""
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error  # ✅ ТАК
def add_contact(args, contacts):
    """Додає новий контакт."""
    name, phone = args  # Може викинути ValueError
    contacts[name] = phone
    return "Contact added."


@input_error  # ✅ ТАК
def change_contact(args, contacts):
    """Змінює номер телефону контакту."""
    name, phone = args  # Може викинути ValueError
    if not contacts.get(name):
        return "Contact not found."
    contacts[name] = phone
    return "Contact changed."


@input_error  # ✅ ТАК
def phone_username(args, contacts):
    """Повертає номер телефону контакту."""
    name = args[0]  # Може викинути IndexError
    if not contacts.get(name):
        return "Contact not found."
    return contacts[name]


# ❌ НІ - не потребує декоратора
def show_all(contacts):
    """Показує всі контакти."""
    if not contacts:
        return "No contacts found."
    result = ""
    for name, phone in contacts.items():
        result += f"{Fore.LIGHTGREEN_EX}{name}: {phone}\n"
    return result


def help_menu():
    """Показує меню допомоги."""
    return (
        "Available commands:\n"
        "hello - Greet the bot\n"
        "add <name> <phone> - Add a new contact\n"
        "change <name> <phone> - Change an existing contact's phone number\n"
        "phone <name> - Get the phone number of a contact\n"
        "all - Show all contacts\n"
        "close/exit - Exit the program\n"
    )


def main():
    """Головна функція програми."""
    print("Welcome to the assistant bot!")
    contacts = {}
    
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(phone_username(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        elif command == "help":
            print(help_menu())
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()