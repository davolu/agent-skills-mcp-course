---
name: invoice-summary
description: Turns an invoice (PDF or text) into a short, clean summary with the supplier, invoice number, dates, line items, total and anything to check. Use when the user shares an invoice or asks what a bill or invoice says.
---

# Invoice summary

## Steps
1. Read the whole invoice file.
2. Find these fields: supplier, customer, invoice number, invoice date, due date, each line item (description, quantity, unit price, amount), subtotal, tax and total.
3. Check the maths: line amounts should add up to the subtotal, and subtotal plus tax should equal the total.
4. Write the summary in exactly the format below.

## Output format
**Invoice summary**
- Supplier: ...
- Customer: ...
- Invoice no: ... | Date: ... | Due: ...
- Items: one short line per item, like "2 x Item name = £0.00"
- Subtotal: ... | Tax: ... | **Total: ...**
- Check: "Maths adds up" or the exact line that does not add up
- Action: one sentence on what to do next (for example, pay by the due date)

## Rules
- Never guess a value. If a field is missing, write "not found".
- Keep the currency symbol from the invoice.
- Keep it under 12 lines.
