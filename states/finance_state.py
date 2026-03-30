from aiogram.fsm.state import State, StatesGroup

class FinanceState(StatesGroup):
    # income
    waiting_income_amount = State()
    waiting_income_category = State()

    # expense
    waiting_expense_amount = State()
    waiting_expense_category = State()

    # budget
    waiting_budget = State()

    # report (optional future)
    waiting_report_type = State()