import json
import argparse



def add_expense(budget, expenses):
    description = input('ЧТО ВЫ КУПИЛИ: ')
    amount = float(input('Сколько денег потратили: '))
    if budget - amount > 0:
        expenses.append({
            'description': description,
            'amount': amount
        })
        print(f'ты потратил {amount} денег на пакупка {description}')
        return budget - amount
    elif budget - amount < 0:
        print(f'у тебя нет {amount} денег')
        return budget


def show_budget_details(first_budget, budget, expenses, new_budget):
    print(f'сначало было денег {first_budget}')
    print('траты:')
    for expense in expenses:
        print(f'{expense["description"]}: {expense["amount"]}')
    print(f'всего ты потратил {get_total_expenses(expenses)}')
    print(f'было добвалено к балансу {new_budget}')
    print(f' текущий баланс: {budget}')


def get_total_expenses(expenses):
    summ = 0
    for expense in expenses:
        summ += expense['amount']
    return summ


def save_budget_details(initial_budget, expenses, first_budget, filepath):
    budget_information = {
        "first_budget": first_budget,
        "initial_budget": initial_budget,
        "expenses": expenses
    }
    with open(filepath, 'w', encoding = 'utf8') as file:
        json.dump(budget_information, file, ensure_ascii = False)


def load_budget_data(filepath):
    try:
        with open(filepath, 'r') as file:
            budget_data = json.load(file)
            return budget_data['initial_budget'], budget_data['expenses'], budget_data['first_budget']
    except (FileNotFoundError, json.JSONDecodeError):
        return 0, [], 0


def update_budget(budget):
    new_budget = float(input(' сколько денег хотите добавить: '))
    return new_budget, budget + new_budget


def main():
    parser = argparse.ArgumentParser(description="эта программа позволит тебе Добавить траты Показать кол-во оставшихся денег Обновить бюджет")
    parser.add_argument("--filepath", help="Введите название json файла", default='save_budget_details.json')
    args = parser.parse_args()
    print('Добро пожаловать, сдесь вы сможете отслеживать ваши финансы')
    initial_budget,expenses,first_budget = load_budget_data(args.filepath)
    if initial_budget == 0:
        initial_budget = float(input('Пожалуйста введите имеющееся у вас кол-во денег: '))
        first_budget = initial_budget
    if not expenses:
        expenses = []
    budget = initial_budget
    new_budget = 0
    while True:
        choice = int(input('Что бы вы хотели сделать? 1. Добавить траты 2. Показать кол-во оставшихся денег 3. Обновить бюджет 4. Выйти : '))
        if choice == 1:
            budget = add_expense(budget, expenses)
        elif choice == 2:
            show_budget_details(first_budget, budget, expenses, new_budget)
        elif choice == 3:
            new_budget, budget = update_budget(budget)
        elif choice == 4:
            save_budget_details(budget, expenses, first_budget, args.filepath)
            break


if __name__ == '__main__':
    main()