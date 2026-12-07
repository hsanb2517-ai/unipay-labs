# ЛР1: заготовленный сервис. Допишите отмеченный метод и подключите объекты.
from app.support.types import CheckResult, checked, identifier, choice, boolean, date_only, Repository


from app.support.types import name as valid_name, country as valid_country


from app.support.errors import DomainError


from app.domain.card import Card


class CardService:
    def __init__(self, repository, rules=()):
        self._repository = repository
        pass

    def register(self, entity):
        return self._repository.add(entity)

    def get(self, key):
        return self._repository.get(key)

    def activate(self, key):
        self.get(key).activate()

    # Блокировка карты через её метод
    def block(self, key):
        self.get(key).block()

    def unblock(self, key):
        self.get(key).unblock()

    def close(self, key):
        self.get(key).close()

    def check(self, key, context):
        entity = self.get(key)
        result = entity.availability(context.as_of)
        if not result.allowed:
            return result
        if entity.card_type != "STANDARD":
            return CheckResult(False, "CARD_TYPE_DENIED")
        if context.channel == "ONLINE" and not entity.online_enabled:
            return CheckResult(False, "CARD_ONLINE_DISABLED")
        return CheckResult(True)


from app.support.types import Repository


# Ниже — прежний рабочий путь. Перенесите поведение, затем обновите
# make_entity, invoke, view и new_service: сигнатуры должны сохраниться.
from app.support.types import CheckResult, checked, identifier, choice, boolean, date_only, Repository
from app.support.types import name as valid_name, country as valid_country
from app.support.errors import DomainError

# Теперь make_entity создаёт объект Card, а не словарь
def make_entity(card_id, customer_id, account_id, expiration_date, card_type, online_enabled=True, contactless_enabled=True):
    return Card(card_id, customer_id, account_id, expiration_date, card_type, online_enabled, contactless_enabled)

def _new_legacy_service(repository):
    return CardService(repository)

# view возвращает словарь с данными объекта
def view(entity):
    return {
        "card_id": entity.card_id,
        "customer_id": entity.customer_id,
        "account_id": entity.account_id,
        "expiration_date": entity.expiration_date,
        "card_type": entity.card_type,
        "online_enabled": entity.online_enabled,
        "contactless_enabled": entity.contactless_enabled,
        "status": entity.status,
    }

# invoke вызывает методы сервиса
def invoke(service, method, *args, **kwargs):
    if method == "register":
        return service.register(args[0])
    if method == "get":
        return service.get(args[0])
    if method == "activate":
        return service.activate(args[0])
    if method == "block":
        return service.block(args[0])
    if method == "unblock":
        return service.unblock(args[0])
    if method == "close":
        return service.close(args[0])
    if method == "check":
        return service.check(args[0], args[1])
    raise ValueError(method)


from app.support.types import Repository

# Создание нового сервиса
def new_service(repository=None):
    return _new_legacy_service(repository if repository is not None else Repository("card_id"))