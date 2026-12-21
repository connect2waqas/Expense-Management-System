import csv
from pathlib import Path


from expense_tracker.storage.transaction_storage import load_transactions


def export_transactions_to_csv(
    destination_path: str | Path
) -> Path:

    if not isinstance(destination_path, (str, Path)):
        raise TypeError("Destination path must be a string or Path object.")

    if isinstance(destination_path, str) and not destination_path.strip():
        raise ValueError("Destination path cannot be empty.")

    file_path = Path(destination_path)

    transactions = load_transactions()

    fieldnames = [
        "transaction_id",
        "transaction_type",
        "amount",
        "category",
        "date",
        "description"
    ]

    try:
        with file_path.open(
            mode="w",
            newline="",
            encoding="utf-8"
        ) as csv_file:

            writer = csv.DictWriter(
                csv_file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            for transaction in transactions:

                writer.writerow({
                    "transaction_id": transaction.transaction_id,
                    "transaction_type": transaction.transaction_type,
                    "amount": str(transaction.amount),
                    "category": transaction.category,
                    "date": transaction.date,
                    "description": transaction.description
                })

    except (OSError, csv.Error) as exc:
        raise OSError(
            f"Failed to export transactions to '{file_path}'."
        ) from exc

    return file_path
