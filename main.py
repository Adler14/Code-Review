from handlers.commands import start, show_help, handle_add
import services.budget_service as service

def main():
    print("Бот запущений. Введіть /start або exit для виходу.")
    while True:
        text = input(">> ")
        if text.lower() == "exit":
            break
        
        parts = text.split()
        if not parts: continue
        
        cmd = parts[0].lower()
        if cmd == "/start": print(start())
        elif cmd == "/help": print(show_help())
        elif cmd == "/report": print(service.get_report())
        elif cmd == "add": print(handle_add(parts))
        else: print("Невідома команда.")

if __name__ == "__main__":
    main()