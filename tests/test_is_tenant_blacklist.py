from src.models import BlacklistedTenant, Parameters
from src.manager import Manager

def test_blacklisted_tenant_model_fields():
    entry = BlacklistedTenant(name="Jan Kowalski", reason="Zaleganie z czynszem")
    assert entry.name == "Jan Kowalski"
    assert entry.reason == "Zaleganie z czynszem"

def test_tenant_on_blacklist_returns_true():
    manager = Manager(Parameters())
    assert manager.is_tenant_blacklisted("Marek Zielinski") is True
    assert manager.is_tenant_blacklisted("Anna Wojcik") is True
    assert manager.is_tenant_blacklisted("Tomasz Lewandowski") is True


def test_current_tenants_are_not_blacklisted():
    """Najemcy z data/tenants.json nie są na czarnej liście."""
    manager = Manager(Parameters())
    assert manager.is_tenant_blacklisted("Jan Nowak") is False
    assert manager.is_tenant_blacklisted("Adam Kowalski") is False
    assert manager.is_tenant_blacklisted("Ewa Adamska") is False


def test_blacklist_check_is_case_insensitive():
    manager = Manager(Parameters())
    assert manager.is_tenant_blacklisted("marek zielinski") is True
    assert manager.is_tenant_blacklisted("ANNA WOJCIK") is True


def test_tenant_added_to_blacklist_is_detected():
    """Osoba dopisana do manager.blacklist po utworzeniu managera jest wykrywana."""
    manager = Manager(Parameters())
    assert manager.is_tenant_blacklisted("Jan Nowak") is False

    manager.blacklist.append(BlacklistedTenant(
        name="Jan Nowak",
        reason="Podrobione zaswiadczenie o zarobkach"
    ))

    assert manager.is_tenant_blacklisted("Jan Nowak") is True