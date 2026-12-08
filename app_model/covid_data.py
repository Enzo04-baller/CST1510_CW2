class CovidData:

    def __init__(self, df):
        self.df = df

    def total_records(self):
        return len(self.df)

    def total_cases(self):
        return self.df["cases"].sum()

    def total_deaths(self):
        return self.df["deaths"].sum()