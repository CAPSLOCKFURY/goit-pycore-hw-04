import sys
import phone_registry

def hello_command_handler() -> str:
    return "How can I help you?"

def add_command_handler(name: str, number: str) -> str:
    phone_registry.save_phone(name, number)
    return "Successfully saved phone number"

def change_command_handler(name: str, number: str) -> str:
    if not phone_registry.find_phone(name):
        return f"Phone number for name {name}, doesn't exist"
    else :
        phone_registry.save_phone(name, number)
        return "Successfully changed phone number"

def phone_command_handler(name: str) -> str:
    phone_number = phone_registry.find_phone(name)
    if not phone_number:
        return f"Phone number for name {name}, doesn't exist"
    else:
        return f"Phone number for name {name} is '{phone_number}'"

def all_command_handler() -> str:
    phone_numbers = phone_registry.get_all_saved_phones()
    if len(phone_numbers) == 0:
        return "No saved phone numbers"
    else:
        return "All saved phone numbers: \n" + "\n".join(f"{name}: {phone}" for name, phone in phone_numbers)

def exit_command_handler() -> str:
    sys.exit(0)

