from datetime import datetime

from database.json_store import JsonStore
from utils.auth import hash_password, verify_password
from utils.logger import Logger

logger = Logger.get_logger()

class GameRepository:
    """
    Stores users and game subscriptions as dictionaries inside the
    ``data`` folder (``data/users.json`` and ``data/games.json``).
    """

    def __init__(self):
        self.users = JsonStore("users.json")
        self.games = JsonStore("games.json")

#   ---------- User Operations ----------
    def register_user(self, email: str, password: str) -> dict:
        """Create a new account. Raises ValueError if the email is taken."""

        if self.get_user_by_email(email):
            raise ValueError(f"An account already exists for {email}")

        salt, password_hash = hash_password(password)
        user = self.users.insert({
            "email": email,
            "password_salt": salt,
            "password_hash": password_hash,
            "created_at": datetime.utcnow().isoformat(),
        })
        logger.info(f"User registered: {email}")
        return user

    def authenticate(self, email: str, password: str) -> dict | None:
        """Return the user dict if the email/password match, else None."""

        user = self.get_user_by_email(email)
        if not user or "password_hash" not in user:
            return None

        if verify_password(password, user["password_salt"], user["password_hash"]):
            return user
        return None

    def get_user_by_email(self, email: str) -> dict | None:
        return self.users.find_one(email=email)

#  ---------- Game Subscription ----------
    def subscribe_game(
        self,
        user: dict,
        app_id: str,
        game_name: str,
        target_price: float,) -> dict:

        subscription = self.games.insert({
            "app_id": app_id,
            "game_name": game_name,
            "target_price": target_price,
            "user_id": user["id"],
        })
        logger.info(f"{game_name} subscribed by {user['email']}")
        return subscription

    def _join_with_email(self, games: list[dict]) -> list[dict]:
        users_by_id = {u["id"]: u for u in self.users.all()}

        joined = []
        for g in games:
            user = users_by_id.get(g.get("user_id"))
            joined.append({
                "email": user["email"] if user else None,
                "app_id": g.get("app_id"),
                "game_name": g.get("game_name"),
                "target_price": g.get("target_price"),
            })
        return joined

    def get_subscriptions(self) -> list[dict]:
        return self._join_with_email(self.games.all())

    def get_subscriptions_for_user(self, user_id: int) -> list[dict]:
        return self._join_with_email(self.games.find(user_id=user_id))

    def get_subscription_by_app_id(self, app_id: str) -> list[dict]:
        return self._join_with_email(self.games.find(app_id=app_id))

    def delete_subscription(self, app_id: str, email: str) -> None:
        user = self.get_user_by_email(email)
        if not user:
            return
        self.games.delete(app_id=app_id, user_id=user["id"])
        logger.info(f"Subscription removed for {email}")

    def close(self) -> None:
        # Nothing to close for a file-backed store.
        return None