import pandas as pd


class ExcelLoader:
    """
    Loads only the auxDBC sheet from an Excel report.
    """

    def __init__(self):
        self.df = None

    def load_report(self, file_path):
        """
        Load only the auxDBC sheet.

        Parameters
        ----------
        file_path : str
            Path to Excel report.
        """

        self.df = pd.read_excel(
            file_path,
            sheet_name="auxDBC",
            header=1
        )

        return self.df