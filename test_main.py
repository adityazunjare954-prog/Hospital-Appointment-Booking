
from unittest.mock import patch
from main import main


def test_main_exit():
    with patch("builtins.input", return_value="4"):
        main()
