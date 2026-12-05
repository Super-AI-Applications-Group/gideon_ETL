import main


def test_main_calls_print_h(monkeypatch):
    calls = []
    monkeypatch.setattr(main, "printH", lambda: calls.append(True))
    main.main()
    assert calls == [True]
