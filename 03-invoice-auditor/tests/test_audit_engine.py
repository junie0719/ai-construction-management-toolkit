

from copy import deepcopy
from decimal import Decimal

import pytest

from audit_engine import audit_documents


def make_item(description, quantity, unit_price):

    quantity = Decimal(str(quantity))
    unit_price = Decimal(str(unit_price))

    return {
        "description": description,
        "quantity": str(quantity),
        "unit_price": str(unit_price),
        "line_total": str(quantity * unit_price)
    }


def update_totals(document):

    subtotal = sum(
        Decimal(item["line_total"])
        for item in document["items"]
    )

    tax = subtotal * Decimal("0.05")

    document["subtotal"] = str(subtotal)
    document["tax"] = str(tax)
    document["total"] = str(subtotal + tax)

    return document


@pytest.fixture
def purchase_order():

    return update_totals({
        "document_type": "purchase_order",
        "document_number": "PO-2026-014",
        "supplier": "Prairie Construction Supplies Ltd.",
        "currency": "CAD",
        "items": [
            make_item("Concrete", 100, 100),
            make_item("Steel beams", 20, 400),
            make_item("Rebar", 100, 50),
            make_item("Delivery", 1, 2000)
        ]
    })


@pytest.fixture
def correct_invoice(purchase_order):

    invoice = deepcopy(purchase_order)

    invoice["document_type"] = "invoice"
    invoice["document_number"] = "INV-2026-089"
    invoice["purchase_order_number"] = "PO-2026-014"

    return invoice


def has_finding(result, category):

    return any(
        finding["category"] == category
        for finding in result["findings"]
    )


# Test 1: Correct invoice
def test_correct_invoice(purchase_order, correct_invoice):

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert result["status"] == "Matched"
    assert result["issue_count"] == 0
    assert result["total_difference"] == "0.00"


# Test 2: Incorrect unit price
def test_unit_price(purchase_order, correct_invoice):

    correct_invoice["items"][1] = make_item(
        "Steel beams", 20, 460
    )

    update_totals(correct_invoice)

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert has_finding(result, "Unit price")
    assert result["subtotal_difference"] == "1200.00"


# Test 3: Excess quantity
def test_excess_quantity(purchase_order, correct_invoice):

    correct_invoice["items"][2] = make_item(
        "Rebar", 120, 50
    )

    update_totals(correct_invoice)

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert has_finding(result, "Quantity")
    assert result["subtotal_difference"] == "1000.00"


# Test 4: Duplicate charge
def test_duplicate_charge(purchase_order, correct_invoice):

    correct_invoice["items"].append(
        make_item("Delivery", 1, 2000)
    )

    update_totals(correct_invoice)

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert has_finding(result, "Potential duplicate")
    assert result["subtotal_difference"] == "2000.00"


# Test 5: Unauthorized item
def test_unauthorized_item(purchase_order, correct_invoice):

    correct_invoice["items"].append(
        make_item("Handling fee", 1, 750)
    )

    update_totals(correct_invoice)

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert has_finding(result, "Unauthorized item")
    assert result["subtotal_difference"] == "750.00"


# Test 6: Incorrect tax
def test_incorrect_tax(purchase_order, correct_invoice):

    correct_invoice["tax"] = "1500.00"
    correct_invoice["total"] = "26500.00"

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert has_finding(result, "Tax")


# Test 7: Incorrect PO reference
def test_incorrect_reference(purchase_order, correct_invoice):

    correct_invoice["purchase_order_number"] = "PO-9999"

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert has_finding(result, "Document reference")


# Test 8: Incorrect line total
def test_incorrect_line_total(purchase_order, correct_invoice):

    correct_invoice["items"][0]["line_total"] = "11000"

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert has_finding(result, "Calculation")


# Test 9: Missing item
def test_missing_item(purchase_order, correct_invoice):

    correct_invoice["items"].pop()

    update_totals(correct_invoice)

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert has_finding(result, "Missing item")


# Test 10: Missing supplier information
def test_missing_supplier(purchase_order, correct_invoice):

    correct_invoice["supplier"] = "null"

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert has_finding(result, "Supplier")
    assert result["status"] == "Review Required"


# Test 11: Complete discrepancy scenario
def test_combined_discrepancies(
    purchase_order, correct_invoice
):

    correct_invoice["items"][1] = make_item(
        "Steel beams", 20, 460
    )

    correct_invoice["items"][2] = make_item(
        "Rebar", 120, 50
    )

    correct_invoice["items"].append(
        make_item("Delivery", 1, 2000)
    )

    correct_invoice["items"].append(
        make_item("Handling fee", 1, 750)
    )

    update_totals(correct_invoice)

    result = audit_documents(
        purchase_order, correct_invoice
    )

    assert result["po_total"] == "26250.00"
    assert result["invoice_total"] == "31447.50"
    assert result["subtotal_difference"] == "4950.00"
    assert result["tax_difference"] == "247.50"
    assert result["total_difference"] == "5197.50"
    assert result["status"] == "Review Required"

    assert has_finding(result, "Unit price")
    assert has_finding(result, "Quantity")
    assert has_finding(result, "Potential duplicate")
    assert has_finding(result, "Unauthorized item")
