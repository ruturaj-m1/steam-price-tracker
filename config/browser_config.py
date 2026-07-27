from config.config import Config

class BrowserConfig:

    NAME = Config.settings["browser"]["name"]

    HEADLESS = Config.settings["browser"]["headless"]

    IMPLICIT_WAIT = Config.settings["browser"]["implicit_wait"]

    EXPLICIT_WAIT = Config.settings["browser"]["explicit_wait"]

    PAGE_LOAD_TIMEOUT = Config.settings["browser"]["page_load_timeout"]
