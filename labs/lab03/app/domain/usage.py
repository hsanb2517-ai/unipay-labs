from abc import ABC, abstractmethod
from app.support.types import CheckResult, checked, identifier, choice, boolean, date_only, Repository
from app.support.types import name as valid_name, country as valid_country
from app.support.errors import DomainError


# Общий интерфейс правила.
# ABC + @abstractmethod запрещают создавать экземпляр CardUsageRule напрямую.
class CardUsageRule(ABC):
    @abstractmethod
    def check(self, entity, context):
        raise NotImplementedError


# Правило допустимых типов карт.
# frozenset защищает конфигурацию от внешних изменений.
class AllowedCardTypeRule(CardUsageRule):
    def __init__(self, values):
        self._values = frozenset(values)
        for value in self._values:
            choice(value, ('STANDARD', 'VIRTUAL'), "INVALID_CONFIG")

    def check(self, entity, context):
        if entity.card_type not in self._values:
            return CheckResult(False, "CARD_TYPE_DENIED")
        return CheckResult(True)


# Правило запрета онлайн-операций при отключённом online_enabled.
# denied_channel позволяет настроить канал (по умолчанию ONLINE) — для бонуса.
class OnlineUsageRule(CardUsageRule):
    def __init__(self, denied_channel="ONLINE"):
        self._channel = denied_channel

    def check(self, entity, context):
        if context.channel == self._channel and not entity.online_enabled:
            return CheckResult(False, "CARD_ONLINE_DISABLED")
        return CheckResult(True)