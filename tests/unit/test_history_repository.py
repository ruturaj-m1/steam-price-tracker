from database.history_repository import HistoryRepository

def test_save_price_history():
    repository = HistoryRepository()
    repository.save_price_history(
        app_id="1091500",
        current_price=1499,
        discount=50
    )
    history = repository.get_price_history(
        "1091500"
    )
    assert len(history) > 0
    repository.close()

def test_latest_price():
    repository = HistoryRepository()
    latest = repository.get_latest_price(
        "1091500"
    )
    assert latest is not None
    repository.close()