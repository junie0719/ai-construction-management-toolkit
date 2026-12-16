
import json
from pathlib import Path

import requests
import streamlit as st

from extractor import extract_document
from audit_engine import audit_documents


BASE_DIR = Path(__file__).parent
SAMPLE_DIR = BASE_DIR / "sample_documents"

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:7b"


st.set_page_config(
    page_title="AI Invoice Auditor",
    page_icon="📋",
    layout="wide"
)


def format_money(value):
    return f"${float(value):,.2f}"


def generate_ai_summary(result):

    prompt = f"""
You are a construction procurement audit assistant.

Write a concise professional audit summary based only
on the verified audit results below.

Include:
1. Overall audit outcome.
2. Financial discrepancy.
3. Most important findings.
4. Recommended next steps.

Rules:
- Do not recalculate any numbers.
- Do not invent information.
- Do not introduce additional findings.
- Missing information requires manual verification.
- Do not authorize payment.
- Keep the response under 200 words.

Audit results:

{json.dumps(result, indent=2)}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "options": {
                "temperature": 0.1
            }
        },
        timeout=180
    )

    response.raise_for_status()

    return response.json()["message"]["content"]


def create_report(result, summary=""):

    lines = [
        "CONSTRUCTION PROCUREMENT AUDIT",
        "=" * 45,
        "",
        f"Purchase Order: {result['purchase_order_number']}",
        f"Invoice: {result['invoice_number']}",
        f"Status: {result['status']}",
        "",
        "FINANCIAL OVERVIEW",
        "-" * 45,
        f"PO Total: {format_money(result['po_total'])}",
        f"Invoice Total: {format_money(result['invoice_total'])}",
        f"Difference: {format_money(result['total_difference'])}",
        f"Subtotal Difference: {format_money(result['subtotal_difference'])}",
        f"Tax Difference: {format_money(result['tax_difference'])}",
        "",
        "AUDIT FINDINGS",
        "-" * 45
    ]

    if not result["findings"]:
        lines.append("No discrepancies detected.")

    for index, finding in enumerate(
        result["findings"], start=1
    ):
        lines.append(
            f"{index}. [{finding['severity']}] "
            f"{finding['category']}"
        )

        lines.append(finding["description"])
        lines.append("")

    lines.extend([
        "",
        "LINE ITEM COMPARISON",
        "-" * 45
    ])

    for item in result["comparisons"]:
        lines.append(
            f"{item['item']}: "
            f"PO {format_money(item['po_amount'])} | "
            f"Invoice {format_money(item['invoice_amount'])} | "
            f"Difference {format_money(item['difference'])} | "
            f"{item['status']}"
        )

    if summary:
        lines.extend([
            "",
            "AI EXECUTIVE SUMMARY",
            "-" * 45,
            summary
        ])

    lines.extend([
        "",
        "DISCLAIMER",
        "AI-assisted preliminary audit.",
        "All extracted values and findings require human review."
    ])

    return "\n".join(lines)


# ---------------------------------
# Session state
# ---------------------------------

for key in ["audit_result", "po_data", "invoice_data"]:

    if key not in st.session_state:
        st.session_state[key] = None

if "ai_summary" not in st.session_state:
    st.session_state.ai_summary = ""


# ---------------------------------
# Sidebar
# ---------------------------------

with st.sidebar:

    st.title("📋 Invoice Auditor")

    st.caption("Construction Procurement Intelligence")

    st.divider()

    st.subheader("Document source")

    source = st.radio(
        "Choose document source",
        ["Sample documents", "Upload documents"]
    )

    st.divider()

    st.subheader("Audit settings")

    tax_rate = st.number_input(
        "Expected tax rate (%)",
        min_value=0.0,
        max_value=30.0,
        value=5.0,
        step=0.5
    )

    st.divider()

    st.subheader("System information")

    st.write("**AI Model:** Qwen 2.5 7B")
    st.write("**Processing:** Local Ollama")
    st.write("**Audit Engine:** Python")
    st.write("**Document Format:** PDF")

    st.caption(
        "Financial calculations are performed "
        "by deterministic Python logic."
    )


# ---------------------------------
# Main interface
# ---------------------------------

st.title("AI Invoice & Purchase Order Auditor")

st.markdown(
    "Compare supplier invoices against authorized purchase "
    "orders and automatically identify procurement discrepancies."
)

st.divider()

col1, col2 = st.columns(2)

po_file = None
invoice_file = None

with col1:

    st.subheader("📄 Purchase Order")

    if source == "Sample documents":

        po_file = SAMPLE_DIR / "purchase_order.pdf"

        st.success("purchase_order.pdf")

    else:

        po_file = st.file_uploader(
            "Upload purchase order",
            type=["pdf"],
            key="po_upload"
        )


with col2:

    st.subheader("🧾 Supplier Invoice")

    if source == "Sample documents":

        selected_invoice = st.selectbox(
            "Select test invoice",
            [
                "Invoice with discrepancies",
                "Correct invoice"
            ]
        )

        filename = (
            "invoice_discrepancies.pdf"
            if selected_invoice == "Invoice with discrepancies"
            else "invoice_correct.pdf"
        )

        invoice_file = SAMPLE_DIR / filename

        st.success(filename)

    else:

        invoice_file = st.file_uploader(
            "Upload supplier invoice",
            type=["pdf"],
            key="invoice_upload"
        )


# ---------------------------------
# Run audit
# ---------------------------------

if st.button(
    "🔍 Run Invoice Audit",
    type="primary",
    use_container_width=True
):

    st.session_state.audit_result = None
    st.session_state.po_data = None
    st.session_state.invoice_data = None
    st.session_state.ai_summary = ""

    if po_file is None or invoice_file is None:

        st.warning("Please provide both PDF documents.")

    else:

        try:

            progress = st.progress(
                0,
                text="Extracting purchase order..."
            )

            po = extract_document(
                po_file,
                "purchase_order"
            )

            progress.progress(
                40,
                text="Extracting supplier invoice..."
            )

            invoice = extract_document(
                invoice_file,
                "invoice"
            )

            progress.progress(
                80,
                text="Running financial validation..."
            )

            result = audit_documents(
                po,
                invoice,
                tax_rate=str(tax_rate / 100)
            )

            st.session_state.po_data = po
            st.session_state.invoice_data = invoice
            st.session_state.audit_result = result

            progress.progress(
                100,
                text="Audit completed."
            )

            st.success("Document audit completed successfully.")

        except Exception as error:

            st.error(f"Audit failed: {error}")


# ---------------------------------
# Display results
# ---------------------------------

result = st.session_state.audit_result

if result:

    st.divider()

    st.header("Audit Overview")

    if result["status"] == "Matched":

        st.success(
            "No discrepancies detected by the audit engine. "
            "Human verification is still required."
        )

    else:

        st.error(
            "Review Required — Potential discrepancies "
            "or missing information detected."
        )

    st.caption(
        f"Audited PO: {result['purchase_order_number']} | "
        f"Invoice: {result['invoice_number']}"
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Purchase Order Total",
        format_money(result["po_total"])
    )

    c2.metric(
        "Invoice Total",
        format_money(result["invoice_total"])
    )

    c3.metric(
        "Total Difference",
        format_money(result["total_difference"])
    )

    c4.metric(
        "Audit Findings",
        result["issue_count"]
    )

    c5, c6, c7 = st.columns(3)

    c5.metric(
        "Subtotal Difference",
        format_money(result["subtotal_difference"])
    )

    c6.metric(
        "Tax Difference",
        format_money(result["tax_difference"])
    )

    c7.metric(
        "High Priority Findings",
        result["high_risk_count"]
    )

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs([
        "Line Item Comparison",
        "Audit Findings",
        "AI Summary",
        "Extracted Data"
    ])


    # -----------------------------
    # Line item comparison
    # -----------------------------

    with tab1:

        st.subheader("Purchase Order vs Invoice")

        table = []

        for item in result["comparisons"]:

            table.append({
                "Material": item["item"],
                "PO Quantity": item["po_quantity"],
                "Invoice Quantity": item["invoice_quantity"],
                "PO Amount": format_money(item["po_amount"]),
                "Invoice Amount": format_money(
                    item["invoice_amount"]
                ),
                "Difference": format_money(item["difference"]),
                "Status": item["status"]
            })

        st.dataframe(
            table,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Financial Discrepancies")

        discrepancies = [
            item for item in result["comparisons"]
            if float(item["difference"]) != 0
        ]

        if discrepancies:

            for item in discrepancies:

                left, right = st.columns([3, 1])

                left.write(f"**{item['item']}**")

                right.write(
                    format_money(item["difference"])
                )

                st.divider()

        else:

            st.success("All line item amounts match.")


    # -----------------------------
    # Audit findings
    # -----------------------------

    with tab2:

        st.subheader("Detected Issues")

        if not result["findings"]:

            st.success("No audit findings.")

        for finding in result["findings"]:

            message = (
                f"**{finding['category']}** — "
                f"{finding['description']}"
            )

            if finding["severity"] == "High":

                st.error(message)

            elif finding["severity"] == "Medium":

                st.warning(message)

            else:

                st.info(message)


    # -----------------------------
    # AI executive summary
    # -----------------------------

    with tab3:

        st.subheader("AI Executive Summary")

        st.caption(
            "The AI explains verified audit findings. "
            "It does not perform financial calculations."
        )

        if st.button(
            "✨ Generate AI Summary",
            use_container_width=True
        ):

            try:

                with st.spinner(
                    "Generating executive summary..."
                ):

                    st.session_state.ai_summary = (
                        generate_ai_summary(result)
                    )

            except Exception as error:

                st.error(
                    f"Summary generation failed: {error}"
                )

        if st.session_state.ai_summary:

            st.markdown(
                st.session_state.ai_summary
            )


    # -----------------------------
    # Extracted data
    # -----------------------------

    with tab4:

        st.subheader("Extraction Transparency")

        st.caption(
            "Review the structured data extracted by the AI "
            "before relying on the audit results."
        )

        with st.expander("Purchase Order JSON"):

            st.json(st.session_state.po_data)

        with st.expander("Invoice JSON"):

            st.json(st.session_state.invoice_data)

        with st.expander("Audit Engine Output"):

            st.json(result)


    # -----------------------------
    # Export
    # -----------------------------

    st.divider()

    st.subheader("Export Audit Results")

    export1, export2 = st.columns(2)

    with export1:

        st.download_button(
            "📥 Download Audit Report",
            data=create_report(
                result,
                st.session_state.ai_summary
            ),
            file_name="invoice_audit_report.txt",
            mime="text/plain",
            use_container_width=True
        )

    with export2:

        st.download_button(
            "📥 Download Audit JSON",
            data=json.dumps(result, indent=4),
            file_name="invoice_audit_results.json",
            mime="application/json",
            use_container_width=True
        )


st.divider()

st.caption(
    "AI Construction Management Toolkit | "
    "Project 03 — Invoice & Purchase Order Auditor | "
    "Human verification required before payment approval."
)

