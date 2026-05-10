import services.budget_service as service

def start():
    return "Вітаємо! Я ваш фінансовий бот. Введіть 'add 100 кава' або /report"

def show_help():
    return "/start, /help, /report, add [сума] [категорія], exit"

def handle_add(args):
    try:
        amount = float(args[1])
        category = " ".join(args[2:]) if len(args) > 2 else "Інше"
        if service.add_expense(amount, category):
            return f"✅ Додано {amount} на {category}"
        return "❌ Сума має бути більшою за 0"
    except (ValueError, IndexError):
        return "❌ Помилка. Приклад: add 150 кава"