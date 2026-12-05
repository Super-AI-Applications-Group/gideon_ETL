from src.hello import printH


def test_print_h_outputs_hello_world(capsys):
    printH()
    assert capsys.readouterr().out == "Hello World\n"
