import click 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

@click.command()
@click.argument("csv_file")

def main(csv_file):
    path = Path(csv_file)

    if not path.exists():
        raise click.ClickException(f"File not found: {csv_file}")


    df = pd.read_csv(csv_file)

    data = df.select_dtypes(include=np.number)

    print("Statistics:")
    print(data.describe())

    data.plot()
    plt.title("Signal Data")
    plt.show()

