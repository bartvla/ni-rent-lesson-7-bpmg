from src.manager import Manager
from src.models import Parameters, Transfer


def make_transfer(amount_pln: float) -> Transfer:
    return Transfer(
        amount_pln=amount_pln,
        date="2025-02-05",
        settlement_year=2025,
        settlement_month=2,
        tenant="tenant-1",
    )


def test_default_limits():
    manager = Manager(Parameters())
    assert manager.min_transfer_pln == -5000.0
    assert manager.max_transfer_pln == 10000.0


def test_transfers_from_file_are_valid():
    manager = Manager(Parameters())
    assert len(manager.transfers) > 0
    assert manager.get_invalid_transfers() == []


def test_transfer_over_max():
    manager = Manager(Parameters())
    transfer = make_transfer(10000.01)
    manager.transfers.append(transfer)
    assert manager.get_invalid_transfers() == [transfer]


def test_refund_under_min():
    manager = Manager(Parameters())
    # zwrot to przelew z ujemna kwota
    transfer = make_transfer(-5000.01)
    manager.transfers.append(transfer)
    assert manager.get_invalid_transfers() == [transfer]


def test_limits_are_inclusive():
    manager = Manager(Parameters())
    manager.transfers.append(make_transfer(10000.0))
    manager.transfers.append(make_transfer(-5000.0))
    assert manager.get_invalid_transfers() == []


def test_limits_can_be_changed():
    manager = Manager(Parameters())
    manager.min_transfer_pln = 0.0
    manager.max_transfer_pln = 2000.0

    # przelewy z pliku maja po 2500, zwrot jest ponizej minimum
    refund = make_transfer(-1.0)
    from_file = list(manager.transfers)
    manager.transfers.append(refund)
    manager.transfers.append(make_transfer(2000.0))
    assert manager.get_invalid_transfers() == from_file + [refund]
