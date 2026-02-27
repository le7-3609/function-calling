class AgentError(Exception):
    """Base exception for all agent-related errors."""
    pass


class TaskNotFoundError(AgentError):
    """Raised when a task with the given code does not exist."""
    def __init__(self, code: str):
        self.code = code
        super().__init__(f"Task with code '{code}' not found.")


class UnknownFunctionError(AgentError):
    """Raised when the AI calls a function not registered in FUNCTIONS."""
    def __init__(self, name: str):
        self.name = name
        super().__init__(f"AI attempted to call unknown function '{name}'.")


class MissingAPIKeyError(AgentError):
    """Raised when the GEMINI_API_KEY environment variable is not set."""
    def __init__(self):
        super().__init__("GEMINI_API_KEY environment variable is not set.")
