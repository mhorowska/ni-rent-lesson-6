
from src.manager import Manager
from src.models import Parameters

def test_settlement_integrity():
    parameters = Parameters()
    manager = Manager(parameters)

    apartment_key = "apart-polanka"
    year, month = 2024, 1

    costs = manager.get_apartment_costs(apartment_key, year, month)
    settlement = manager.get_settlement(apartment_key, year, month)
    tenants_settlements = manager.create_tenants_settlements(settlement)

    total_tenants_due = sum(t.total_due_pln for t in tenants_settlements)
    assert round(total_tenants_due, 2) == round(costs, 2)

def test_get_debtors():
    parameters = Parameters()
    manager = Manager(parameters)
    apartment_key = "apart-polanka"  
    month = 1
    year = 2024

    debtors = manager.get_debtors(apartment_key, month, year)


    assert isinstance(debtors, list)
    