class SignalManager:
    """
    Handles all signal-related operations.
    """

    def __init__(self, dataframe):
        self.df = dataframe

    def get_all_signals(self):
        """
        Return all column names.
        """
        return list(self.df.columns)

    def search_signal(self, keyword):
        """
        Return all signals containing the keyword.
        """
        keyword = keyword.lower()

        return [
            signal
            for signal in self.df.columns
            if keyword in signal.lower()
        ]

    def get_signal_data(self, signal_name):
        """
        Return one complete column.
        """
        return self.df[signal_name]

    def get_multiple_signals(self, signal_list):
        """
        Return a dataframe containing only selected columns.
        """
        return self.df[signal_list]