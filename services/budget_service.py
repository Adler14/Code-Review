from models.data_store import transactions

def add_expense(amount: float, category: str) -> bool:
    if amount <= 0:
        return False
    transactions.append({"amount": amount, "category": category})
    return True

def get_total_expenses() -> float:
    return sum(t["amount"] for t in transactions)

def get_report() -> str:
    if not transactions:
        return "Витрат поки немає."
    
    lines = [f"- {t['category']}: {t['amount']} грн" for t in transactions]
    total = get_total_expenses()
    return "📊 Звіт:\n" + "\n".join(lines) + f"\n\n💰 Усього: {total} грн"