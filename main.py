from pages.home_page import HomePage
from pages.search_page import SearchPage

from services.steam_service import SteamService
from services.price_checker import PriceChecker
from database.game_repository import GameRepository
from utils.logger import Logger

logger = Logger.get_logger()


def login_or_register(repository: GameRepository) -> dict:
    """Ask the user to log in to an existing account or create a new one."""

    while True:
        choice = input("Do you have an account? (y/n): ").strip().lower()

        if choice == "y":
            email = input("Email: ").strip()
            password = input("Password: ").strip()

            user = repository.authenticate(email, password)

            if user:
                print(f"Welcome back, {user['email']}!")
                return user

            print("Incorrect email or password. Please try again.\n")

        elif choice == "n":
            email = input("Email: ").strip()
            password = input("Choose a password: ").strip()
            confirm = input("Confirm password: ").strip()

            if password != confirm:
                print("Passwords do not match.\n")
                continue

            try:
                user = repository.register_user(email, password)
                print(f"Account created for {user['email']}!")
                return user

            except ValueError as e:
                print(f"{e} Please log in instead.\n")

        else:
            print("Please enter 'y' or 'n'.\n")


def display_subscriptions(repository: GameRepository, user: dict):
    subscriptions = repository.get_subscriptions_for_user(user["id"])

    if not subscriptions:
        print("\nYou have no game subscriptions yet.")
        return []

    print(f"\nYour current subscriptions ({len(subscriptions)}):")

    for sub in subscriptions:
        print(
            f"  - {sub['game_name']} "
            f"(App ID: {sub['app_id']}) "
            f"-> target price: {sub['target_price']}"
        )

    return subscriptions


def check_existing_subscriptions(
    subscriptions,
    user,
    home_page,
    search_page,
    checker,
):
    """Check all saved subscriptions."""

    if not subscriptions:
        return

    print("\nChecking existing subscriptions...\n")

    for sub in subscriptions:
        logger.info(f"Checking {sub['game_name']}")

        try:
            home_page.open_home_page()
            home_page.search_game(sub["game_name"])
            search_page.select_game(sub["game_name"])

            checker.check_price(
                target_price=sub["target_price"],
                recipient_email=user["email"],
            )

        except Exception as e:
            logger.exception(
                f"Failed to check {sub['game_name']}: {e}"
            )


def main():
    print("=" * 50)
    print("Steam Price Tracker")
    print("=" * 50)

    repository = GameRepository()
    user = login_or_register(repository)

    subscriptions = display_subscriptions(repository, user)

    driver = None
    home_page = None
    search_page = None
    steam_service = None
    checker = None

    def ensure_driver_ready():
        """Lazily create the browser/driver only when it's actually needed."""
        nonlocal driver, home_page, search_page, steam_service, checker

        if driver is not None:
            return

        from utils.driver_factory import DriverFactory

        driver = DriverFactory.get_driver()

        home_page = HomePage(driver)
        search_page = SearchPage(driver)
        steam_service = SteamService(driver)
        checker = PriceChecker(driver)

    try:
        # Only launch the browser here if there's actually something to check.
        if subscriptions:
            ensure_driver_ready()
            check_existing_subscriptions(
                subscriptions,
                user,
                home_page,
                search_page,
                checker,
            )

        while True:

            add_game = input(
                "\nDo you want to add a new game? (y/n): "
            ).strip().lower()

            if add_game != "y":
                print("\nThank you for using Steam Price Tracker!")
                break

            game_name = input(
                "\nEnter Game Name for notification: "
            ).strip()

            target_price = float(
                input("Enter Target Price: ").strip()
            )

            # Browser only opens here, once we actually have what we need to search.
            ensure_driver_ready()

            logger.info(f"Opening Steam for {game_name}")

            home_page.open_home_page()
            home_page.search_game(game_name)
            search_page.select_game(game_name)

            game_details = steam_service.get_game_details()

            repository.subscribe_game(
                user=user,
                app_id=game_details["app_id"],
                game_name=game_details["game_name"],
                target_price=target_price,
            )

            logger.info("Subscription Saved")

            checker.check_price(
                target_price=target_price,
                recipient_email=user["email"],
            )

    except Exception as e:
        logger.exception(e)

    finally:
        if checker:
            checker.close()

        repository.close()

        if driver:
            driver.quit()


if __name__ == "__main__":
    main()