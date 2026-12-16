
from decimal import Decimal, ROUND_HALF_UP
from collections import defaultdict
import re


CENT = Decimal("0.01")
GST_RATE = Decimal("0.05")


def money(value):
    return Decimal(str(value)).quantize(
        CENT, rounding=ROUND_HALF_UP
    )


def normalize(value):
    return re.sub(
        r"[^a-z0-9]+", " ", str(value).lower()
    ).strip()


def item_key(item):
    return normalize(item["description"])


def audit_documents(po, invoice, tax_rate=GST_RATE):

    findings = []
    comparisons = []

    def add_finding(category, severity, description):
        findings.append({
            "category": category,
            "severity": severity,
            "description": description
        })

    # ----------------------------------
    # 1. Document reference validation
    # ----------------------------------

    po_number = po["document_number"]
    invoice_reference = invoice.get("purchase_order_number")

    if not invoice_reference:
        add_finding(
            "Document reference",
            "Medium",
            "Invoice purchase order reference is missing."
        )

    elif normalize(invoice_reference) != normalize(po_number):
        add_finding(
            "Document reference",
            "High",
            f"Invoice references {invoice_reference}, "
            f"but the uploaded PO is {po_number}."
        )

    # ----------------------------------
    # 2. Supplier and currency validation
    # ----------------------------------

    def known(value):
        return normalize(value) not in (
            "", "none", "null", "unknown", "not specified"
        )

    po_supplier = po.get("supplier")
    inv_supplier = invoice.get("supplier")

    if not known(po_supplier) or not known(inv_supplier):
        add_finding(
            "Supplier",
            "Medium",
            "Supplier information requires manual verification."
        )

    elif normalize(po_supplier) != normalize(inv_supplier):
        add_finding(
            "Supplier",
            "High",
            "Supplier names do not match."
        )

    po_currency = po.get("currency")
    inv_currency = invoice.get("currency")

    if not known(po_currency) or not known(inv_currency):
        add_finding(
            "Currency",
            "Medium",
            "Document currency requires manual verification."
        )

    elif normalize(po_currency) != normalize(inv_currency):
        add_finding(
            "Currency",
            "High",
            "Document currencies do not match."
        )

    # ----------------------------------
    # 3. Validate document calculations
    # ----------------------------------

    def validate_totals(document, label):

        calculated_subtotal = Decimal("0")

        for item in document["items"]:

            quantity = Decimal(str(item["quantity"]))
            unit_price = Decimal(str(item["unit_price"]))

            expected = money(quantity * unit_price)
            actual = money(item["line_total"])

            calculated_subtotal += actual

            if expected != actual:
                add_finding(
                    "Calculation",
                    "High",
                    f"{label}: incorrect line total for "
                    f"{item['description']}. "
                    f"Expected ${expected}, found ${actual}."
                )

        subtotal = money(document["subtotal"])
        tax = money(document["tax"])
        total = money(document["total"])

        if money(calculated_subtotal) != subtotal:
            add_finding(
                "Calculation",
                "High",
                f"{label}: line items do not add up "
                "to the stated subtotal."
            )

        expected_tax = money(subtotal * Decimal(str(tax_rate)))

        if expected_tax != tax:
            add_finding(
                "Tax",
                "High",
                f"{label}: expected tax ${expected_tax}, "
                f"found ${tax}."
            )

        if money(subtotal + tax) != total:
            add_finding(
                "Calculation",
                "High",
                f"{label}: subtotal plus tax does not "
                "equal the stated total."
            )

    validate_totals(po, "Purchase order")
    validate_totals(invoice, "Invoice")

    # ----------------------------------
    # 4. Group line items
    # ----------------------------------

    po_groups = defaultdict(list)
    invoice_groups = defaultdict(list)

    for item in po["items"]:
        po_groups[item_key(item)].append(item)

    for item in invoice["items"]:
        invoice_groups[item_key(item)].append(item)

    # ----------------------------------
    # 5. Detect potential duplicates
    # ----------------------------------

    for key, items in invoice_groups.items():

        seen = set()

        for item in items:

            signature = (
                Decimal(str(item["quantity"])),
                money(item["unit_price"]),
                money(item["line_total"])
            )

            if signature in seen:
                add_finding(
                    "Potential duplicate",
                    "High",
                    f"Repeated invoice line detected: "
                    f"{item['description']} "
                    f"(${money(item['line_total'])})."
                )

            seen.add(signature)

    # ----------------------------------
    # 6. Compare authorized line items
    # ----------------------------------

    for key, po_items in po_groups.items():

        description = po_items[0]["description"]

        po_quantity = sum(
            Decimal(str(i["quantity"])) for i in po_items
        )

        po_amount = sum(
            money(i["line_total"]) for i in po_items
        )

        if key not in invoice_groups:

            add_finding(
                "Missing item",
                "Medium",
                f"{description} is not present on the invoice."
            )

            comparisons.append({
                "item": description,
                "po_quantity": str(po_quantity),
                "invoice_quantity": "0",
                "po_amount": str(money(po_amount)),
                "invoice_amount": "0.00",
                "difference": str(money(-po_amount)),
                "status": "Missing"
            })

            continue

        inv_items = invoice_groups[key]

        inv_quantity = sum(
            Decimal(str(i["quantity"])) for i in inv_items
        )

        inv_amount = sum(
            money(i["line_total"]) for i in inv_items
        )

        issues = []

        if inv_quantity != po_quantity:

            issues.append("Quantity")

            add_finding(
                "Quantity",
                "High" if inv_quantity > po_quantity else "Medium",
                f"{description}: PO quantity {po_quantity}, "
                f"invoice quantity {inv_quantity}."
            )

        authorized_prices = {
            money(i["unit_price"]) for i in po_items
        }

        for item in inv_items:

            invoice_price = money(item["unit_price"])

            if invoice_price not in authorized_prices:

                if "Unit price" not in issues:
                    issues.append("Unit price")

                add_finding(
                    "Unit price",
                    "High",
                    f"{description}: invoice unit price "
                    f"${invoice_price} does not match "
                    "authorized PO pricing."
                )

        difference = money(inv_amount - po_amount)

        if difference != 0 and not issues:
            issues.append("Amount")

            add_finding(
                "Amount",
                "High",
                f"{description}: line amount differs "
                f"by ${difference}."
            )

        comparisons.append({
            "item": description,
            "po_quantity": str(po_quantity),
            "invoice_quantity": str(inv_quantity),
            "po_amount": str(money(po_amount)),
            "invoice_amount": str(money(inv_amount)),
            "difference": str(difference),
            "status": ", ".join(issues) if issues else "Match"
        })

    # ----------------------------------
    # 7. Detect unauthorized charges
    # ----------------------------------

    for key, items in invoice_groups.items():

        if key not in po_groups:

            amount = sum(
                money(i["line_total"]) for i in items
            )

            quantity = sum(
                Decimal(str(i["quantity"])) for i in items
            )

            description = items[0]["description"]

            add_finding(
                "Unauthorized item",
                "High",
                f"{description} is not listed on the PO. "
                f"Invoice amount: ${money(amount)}."
            )

            comparisons.append({
                "item": description,
                "po_quantity": "0",
                "invoice_quantity": str(quantity),
                "po_amount": "0.00",
                "invoice_amount": str(money(amount)),
                "difference": str(money(amount)),
                "status": "Unauthorized"
            })

    # ----------------------------------
    # 8. Calculate financial differences
    # ----------------------------------

    po_total = money(po["total"])
    invoice_total = money(invoice["total"])

    difference = money(invoice_total - po_total)

    subtotal_difference = money(
        money(invoice["subtotal"]) - money(po["subtotal"])
    )

    tax_difference = money(
        money(invoice["tax"]) - money(po["tax"])
    )

    high_risk_count = sum(
        f["severity"] == "High" for f in findings
    )

    status = (
        "Review Required" if findings else "Matched"
    )

    return {
        "purchase_order_number": po_number,
        "invoice_number": invoice["document_number"],
        "po_total": str(po_total),
        "invoice_total": str(invoice_total),
        "total_difference": str(difference),
        "subtotal_difference": str(subtotal_difference),
        "tax_difference": str(tax_difference),
        "issue_count": len(findings),
        "high_risk_count": high_risk_count,
        "status": status,
        "findings": findings,
        "comparisons": comparisons
    }


# ----------------------------------
# Test using sample PDF documents
# ----------------------------------

if __name__ == "__main__":

    import json
    from pathlib import Path
    from extractor import extract_document

    folder = Path(__file__).parent / "sample_documents"

    print("Extracting purchase order...")

    po = extract_document(
        folder / "purchase_order.pdf",
        "purchase_order"
    )

    print("Extracting invoice...")

    invoice = extract_document(
        folder / "invoice_discrepancies.pdf",
        "invoice"
    )

    print("Running audit...")

    result = audit_documents(po, invoice)

    print(json.dumps(result, indent=4))

