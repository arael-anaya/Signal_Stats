import pandas as pd
from signal_stats.cli import main

def test_csv_read(tmp_path):
    csv = tmp_path / "test.csv"
    csv.write_text("a,b\n1,2\n3,4\n")

    df = pd.read_csv(csv)

    assert df["a"].mean() == 2