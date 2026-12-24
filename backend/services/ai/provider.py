"""Camada AI Provider: interface única para provedores de IA.

O NERO só conhece esta interface. O primeiro conector é o OpenCode
(API local). Para trocar de gerenciador, basta criar outro conector
com os mesmos métodos.
"""

from abc import ABC, abstractmethod


class AIProvider(ABC):
    """Interface que todo provedor de IA deve implementar."""

    @abstractmethod
    def list_models(self) -> list[dict]:
        """Retorna os modelos disponíveis: [{id, name, provider}]."""

    @abstractmethod
    def chat(self, messages: list[dict], model: str | None = None) -> str:
        """Envia mensagens e retorna a resposta completa."""

    @abstractmethod
    def test_connection(self) -> bool:
        """Verifica se o provedor está acessível."""
