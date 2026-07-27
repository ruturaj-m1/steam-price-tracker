from database.game_repository import GameRepository

def test_add_subscription():
    repository = GameRepository()
    user = (
        repository.get_user_by_email("test@example.com")
        or repository.register_user("test@example.com", "TestPass123")
    )
    repository.subscribe_game(
        user=user,
        app_id="1091500",
        game_name="Cyberpunk 2077",
        target_price=1200,
    )
    subscriptions = repository.get_subscriptions()
    assert len(subscriptions) > 0
    repository.close()

def test_find_subscription():
    repository = GameRepository()
    result = repository.get_subscription_by_app_id("1091500")
    assert len(result) > 0
    assert result[0]["app_id"] == "1091500"
    repository.close()