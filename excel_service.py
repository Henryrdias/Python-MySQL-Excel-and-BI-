import pandas as pd

def read_excel(file):
    try:
        data = pd.read_excel(file)
        return data
    except Exception as e:
        print(f"Erro ao ler o Excel: {e}")
        return None