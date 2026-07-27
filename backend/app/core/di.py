from typing import Any, Callable, Dict

class Container:
    """A very small dependency container for MVP."""
    def __init__(self):
        self._providers: Dict[str, Callable[[], Any]] = {}

    def register(self, name: str, provider: Callable[[], Any]) -> None:
        self._providers[name] = provider

    def resolve(self, name: str) -> Any:
        provider = self._providers.get(name)
        if provider is None:
            raise KeyError(f"Provider not found: {name}")
        return provider()

container = Container()
