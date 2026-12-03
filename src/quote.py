"""
responsável por atualizar e manter os dados das cotações que o programa recebe
"""
from dataclasses import dataclass, field

@dataclass
class Quote:
    symbol: str
    fields: dict = field(default_factory=dict)

    def update(self, values: dict) -> bool:
        """Atualiza os dados e informa se algum campo mudou."""

        changed = any(
            key not in self.fields or self.fields[key] != value
            for key, value in values.items()
        )

        self.fields.update(values)

        return changed
