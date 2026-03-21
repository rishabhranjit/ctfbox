from typing import *
from enum import Enum

# TODO: better naming scheme + more diverse types (this system could be reworked)
class LoginHandler(Enum):
    USERNAME_PASSWORD = 0
    EMAIL_PASSWORD = 1
    EMAIL = 2
    OAUTH = 3
    USE_WEB = 4 

@dataclass
class Challenge:
    name: str
    category: str
    author: str
    value: int
    
    solved: bool
    guesses_left: int = -1 # -1 means infinite
    
    downloads: List[str]
    description: str

class BaseAPI:
    @staticmethod
    def get_supported_login_handlers() -> List[LoginHandler] | Literal[-1]:
        """Returns a list of supported login methods. If -1 is returned, it must be done through the web & the cookies and headers must be extracted."""
        raise NotImplementedError()

    @staticmethod
    def is_of_type(url) -> bool:
        """Returns a value if the provided url is of the CTF type supported by the current API."""
        raise NotImplementedError()

    def __init__(base_url):
        self.base_url = base_url
        self.cookies = []
        self.headers = []
        initialize_api()

    def initialize_api():
        """Initialization method used by the API. Do not overwrite __init__!"""
        pass

    def get_oauth_url() -> str:
        """Only to be implemeneted if the API supported OAUTH. Returns the link provided by OAUTH"""
        raise NotImplementedError()

    def can_remember_login() -> bool:
        """Returns true if the API can remember logins. If true, it will require login to return the info to be saved."""
        raise NotImplementedError()

    def login_oauth(response) -> bool:
        # TODO: No clue how to implmement this well? Selenium browser & wait for success then extract cookies/headers?
        raise NotImplementedError()

    def login_web(response) -> bool:
        # TODO: No clue how to implement this either, most likely a popup saying press confirm when logged in then extract cookies/headers?

    def login(credentials: Dictionary[Any, Any]) -> Tuple[bool, Dictionary[Any, Any] | None]:
        """Will do the login action. Will not be called if OAUTH/web based.

           Will return a tuple where the first item is the status and the second is the credentials to save (if applicable)"""
        raise NotImplementedError()

    def get_competition_status() -> bool:
        """Returns true if the CTF is currently active/enabled, otherwise will return false."""
        raise NotImplementedError()

    def get_comeptition_time() -> int:
        """Returns the amount of time left in the competition, -1 if infinite"""
        raise NotImplementedError()

    def get_categories() -> List[str]:
        """Returns a list of categories"""
        raise NotImplementedError()

    def get_challenges() -> Dictionary[str, List[Challenge]]:
        """Returns a dictionary where key is the category and the value is the list of challenges"""
        raise NotImplementedError()

    def submit_flag(challenge: Challenge, flag: str) -> bool:
        """Submits a flag, returns true if successful, false if not"""
        raise NotImplementedError()

    def get_leaderboard() -> List[Tuple(str, int)]:
        """Returns a list of tuples containing team name and point value"""
        raise NotImplementedError()

    def get_name() -> str:
        """Returns the currently logged in user's name"""
        raise NotImplementedError()

    def get_team_name() -> str:
        """Returns the team name (if applicable)"""
        raise NotImplementedError()

    # TODO: handle more statistics like challenges solved?
    def get_team_statistics(team_name: str) -> List[Tuple[str, int]]:
        """Returns the statstics of a given team, being a list of a tuple with username and points gained"""
        raise NotImplementedError()
