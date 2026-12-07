# ЛР5: стандартные зависимости пока создаёт сам сервис.
# Перенесите их сюда, сохранив явно переданные объекты.
from app.services.card_service import CardService
from app.domain.usage import AllowedCardTypeRule, OnlineUsageRule
from app.support.types import Repository


def build_service(repository=None, rules=None):
    if repository is None:
        repository = Repository("card_id")
    if rules is None:
        rules = (AllowedCardTypeRule({"STANDARD"}), OnlineUsageRule())
    return CardService(repository, rules)
