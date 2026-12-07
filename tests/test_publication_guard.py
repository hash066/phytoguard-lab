import pytest

from src.disease.train_baselines import main


def test_refuse_publication_while_paper_a_nogo():
    with pytest.raises(SystemExit, match="Publication scoring refused"):
        main(["--publication"])
