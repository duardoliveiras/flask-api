import pandas as pd

class HistoricalService():

    def get_amount(self, year: int):
        try:
            df = pd.read_csv("data/historical.csv")
            amount_year = df.loc[df["year"] == year]["amount"]

            if len(amount_year) == 0:
                return 0
            else:
                sum = 0
                for amount in amount_year:
                    sum += amount
                return round(sum, 2)
        except Exception as e:
            print(e)
            raise Exception("Erro ao ler arquivo")
