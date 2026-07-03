from core.excel_loader import ExcelLoader
from core.signal_manager import SignalManager


def main():

    file_path = input("Enter Excel file path: ")

    loader = ExcelLoader()
    df = loader.load_report(file_path)

    manager = SignalManager(df)

    print("\nExcel Loaded Successfully!")

    print("\nTotal Signals :", len(manager.get_all_signals()))

    while True:

        keyword = input("\nSearch Signal (or 'exit'): ")

        if keyword.lower() == "exit":
            break

        results = manager.search_signal(keyword)

        if not results:
            print("\nNo signals found.")
            continue

        print("\nMatching Signals:\n")

        for i, signal in enumerate(results, 1):
            print(f"{i}. {signal}")


if __name__ == "__main__":
    main()