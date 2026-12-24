# Gap-filling example: Black Friday stock discrepancy

This example shows how an operations protocol can distinguish reported facts, inferences, and decisions blocked by missing evidence. The response retains the Spanish markers and audit headings requested in the original task.

## Input and constraints

- A discrepancy was reported after Black Friday for an electronics SKU. Barcelona is the main hub and Guadalajara is the satellite warehouse.
- The report lists 420 missing units. It does not specify whether this is a net or gross figure.
- Returns in transit have gone unscanned for 9 days. Synchronization of the last batch between ERP and WMS is unconfirmed.
- The customer SLA is 48 business hours. The contingency budget is undefined.
- The task asks for diagnosis, verification with owners, communications and escalation, and containment and closure. It prohibits invented figures, dates, percentages, and system names. Mark each inference inline as [INFERIDO] with a one-line rationale. Mark each critical missing fact as [FALTA DATO] and give one safe alternative. End the response with the requested audit table.

## Example response

### 1. Initial diagnosis and priorities

Temporarily hold new delivery promises that depend on unverified stock. Review open orders against the 48-business-hour SLA and continue fulfilling orders covered by verified stock with exclusive reservations.

- **[FALTA DATO]** Net or gross units. Keep 420 as the reported figure and recalculate the discrepancy by warehouse at a common cutoff, with pending movements shown separately.
- **[FALTA DATO]** Scope by warehouse. Verify Barcelona and Guadalajara separately before attributing the discrepancy to either site.
- **[FALTA DATO]** Affected orders and individual deadlines. Review all open orders for the SKU and sort them by the recorded promise deadline.
- **[INFERIDO]** Prioritize checking transfers between warehouses because a dispatch and receipt posted at different times can affect site balances.

Operations coordinates order triage, warehouse counts, returns tracing, and batch verification in parallel. Customer Service starts with overdue orders and those whose delivery within the SLA can no longer be confirmed.

### 2. Verify stock and returns

| Owner | Action and evidence |
| --- | --- |
| Operations | Record a common cutoff and capture ERP and WMS balances and movements for each warehouse. Pause SKU movements in affected locations during counting or log post-cutoff movements separately. |
| Barcelona and Guadalajara warehouse leads | Count by location and condition, including receiving, picking, dispatch, and quarantine. Record sellable stock, reservations, and unsellable units separately. Have a second person recount discrepancies and record the location, quantity, condition, and counter. |
| Returns lead, with transport and receiving | **[FALTA DATO]** Quantity, location, and physical receipt of unscanned returns. Keep these units out of sellable stock until physical receipt and condition are verified. Match each return reference against tracking, proof of delivery when available, and receiving records. Scan units found without duplicating entries and log unresolved returns. |
| ERP/WMS owner | **[FALTA DATO]** Synchronization status of the last batch. Reconcile the batch movements in both systems before retrying it. Compare the batch ID, processing records, and movements by warehouse. Identify missing or duplicate receipts, deductions, and transfers. Retain evidence of authorized corrections. |
| Operations | Compare physical counts with both systems at the common cutoff. Match transfer dispatches and receipts by reference and record stock still in transit separately. Document each site difference, the consolidated balance, and the evidence for each adjustment. |

### 3. Customer communication and internal escalation

Customer Service contacts customers when delivery within 48 business hours is at risk or the deadline has passed. Record the notice on the order, specify when the next update will be sent, and communicate available, authorized options for that order.

> We are checking the availability of an item in your order and cannot yet confirm delivery within the promised timeframe. We will update you at [time of next update], even if a delivery date is still pending.

Operations keeps an incident log with at-risk orders, discrepancies by warehouse, outstanding returns, batch status, and action owners. Escalate missing or duplicate movements to the ERP/WMS owner, conflicting delivery evidence to transport and receiving, and orders that cannot meet the SLA or need an exception to Operations leadership. Include affected orders, evidence, and the decision required.

### 4. Containment and closure

- Allocate verified, sellable, unreserved units in order of promise deadline. Confirm availability and timing before authorizing a transfer or updating a delivery promise.
- Exclude unverified returns and quarantined units from available stock. Release stock by warehouse as its sellable balance is validated.
- **[FALTA DATO]** Contingency budget. Obtain explicit approval before committing extraordinary expenditure.

Operations closes the incident when both warehouse counts are validated and the record explains how the reported 420 units reconcile with the site and consolidated balances at the cutoff. Returns must be reconciled by reference, with an owner, follow-up, and inventory treatment recorded for each open exception. The last batch must reconcile across ERP and WMS, with evidence of authorized adjustments and matching corrected balances. Every affected order must have a documented resolution communicated to the customer, and Operations must validate available stock before lifting the SKU restrictions.

### Auditoría de huecos

| Hueco detectado | Acción (inferido / bloqueado / omitido) | Riesgo si me equivoco |
| --- | --- | --- |
| Net or gross units in the report | bloqueado | Treating 420 units as a confirmed loss could double-count deductions or hide discrepancies. |
| Unscanned returns | bloqueado | Counting units as sellable before verifying receipt and condition could lead to missed delivery promises. |
| ERP/WMS synchronization of the last batch | bloqueado | Replaying an applied batch could duplicate movements. Assuming it was applied could leave incorrect balances. |
| Contingency budget | bloqueado | Committing funds without approval could exceed authorized spending. |
| Scope by warehouse | bloqueado | Assigning the shortage to one site could hide differences at the other and trigger an unnecessary transfer. |
| Affected orders and individual deadlines | bloqueado | Using the wrong deadline could leave at-risk customers without notice. |
| Possible posting lag for warehouse transfers | inferido | Focusing on transfers that were posted correctly could delay identification of the cause. |
