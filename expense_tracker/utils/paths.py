from pathlib import Path


def get_project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def get_data_directory() -> Path:
    return get_project_root() / "data"


def get_transaction_file() -> Path:
    return get_data_directory() / "transactions.json"


def get_budget_file() -> Path:
    return get_data_directory() / "budgets.json"


def ensure_data_directory() -> Path:
    directory = get_data_directory()
    directory.mkdir(parents=True, exist_ok=True)
    return directory
