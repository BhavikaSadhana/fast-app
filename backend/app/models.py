# Simple in-memory user model (not persistent). For demo only.
class User:
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password
