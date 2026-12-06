import pandas as pd
import numpy as np
from scipy import stats
from sklearn.preprocessing import StandardScaler
import logging
from pathlib import Path

# Logging configuration
logging.basicConfig(
    filename="library_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DATA_FILE = Path("books.csv")


def load_books():
    try:
        if not DATA_FILE.exists():
            raise FileNotFoundError("books.csv file not found.")

        data = pd.read_csv(DATA_FILE)

        required_columns = [
            "Book_ID", "Title", "Author",
            "Category", "Available_Copies"
        ]

        if data.empty:
            raise ValueError("Book dataset is empty.")

        if not all(column in data.columns for column in required_columns):
            raise ValueError("Required columns are missing.")

        if data[required_columns].isnull().any().any():
            raise ValueError("Dataset contains missing values.")

        data["Available_Copies"] = pd.to_numeric(
            data["Available_Copies"], errors="raise"
        )

        if (data["Available_Copies"] < 0).any():
            raise ValueError("Available copies cannot be negative.")

        return data

    except Exception as error:
        logging.exception("Error loading books: %s", error)
        print(f"Error: {error}")
        return None


def display_books(data):
    print("\nAVAILABLE BOOKS")
    print(data.to_string(index=False))


def search_book(data, title):
    result = data[
        data["Title"].str.contains(title, case=False, na=False)
    ]

    if result.empty:
        print("Book not found.")
    else:
        print(result.to_string(index=False))

    return result


def issue_book(data, book_id):
    matching_rows = data.index[data["Book_ID"] == book_id]

    if len(matching_rows) == 0:
        print("Book ID not found.")
        return data

    index = matching_rows[0]

    if data.loc[index, "Available_Copies"] <= 0:
        print("No copies available.")
        return data

    data.loc[index, "Available_Copies"] -= 1
    print("Book issued successfully.")

    return data


def return_book(data, book_id):
    matching_rows = data.index[data["Book_ID"] == book_id]

    if len(matching_rows) == 0:
        print("Book ID not found.")
        return data

    index = matching_rows[0]
    data.loc[index, "Available_Copies"] += 1

    print("Book returned successfully.")

    return data


def save_books(data):
    try:
        data.to_csv(DATA_FILE, index=False)
        print("Book records saved successfully.")

    except Exception as error:
        logging.exception("Error saving books: %s", error)
        print(f"Unable to save records: {error}")


def analyze_books(data):
    copies = data["Available_Copies"].to_numpy()

    average = np.mean(copies)
    deviation = np.std(copies)

    print("\nLIBRARY STATISTICS")
    print(f"Total Books: {len(data)}")
    print(f"Average Available Copies: {average:.2f}")
    print(f"Standard Deviation: {deviation:.2f}")

    scaler = StandardScaler()
    scaled_copies = scaler.fit_transform(copies.reshape(-1, 1))

    print("Standardized copy values:")
    print(scaled_copies.flatten())


def main():
    data = load_books()

    if data is None:
        print("Library system could not start.")
        return

    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Display Books")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Analyze Library Data")
        print("6. Save Records")
        print("7. Exit")

        try:
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                display_books(data)

            elif choice == "2":
                title = input("Enter book title: ").strip()
                if not title:
                    print("Please enter a valid title.")
                else:
                    search_book(data, title)

            elif choice == "3":
                book_id = int(input("Enter Book ID: "))
                data = issue_book(data, book_id)

            elif choice == "4":
                book_id = int(input("Enter Book ID: "))
                data = return_book(data, book_id)

            elif choice == "5":
                analyze_books(data)

            elif choice == "6":
                save_books(data)

            elif choice == "7":
                save_books(data)
                print("Thank you for using the Library Management System!")
                break

            else:
                print("Invalid choice. Please select 1 to 7.")

        except ValueError:
            logging.exception("Invalid user input.")
            print("Invalid input. Please enter the correct value.")

        except Exception as error:
            logging.exception("Unexpected application error: %s", error)
            print("Something went wrong. Please try again.")


if __name__ == "__main__":
    main()