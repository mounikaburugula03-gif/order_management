# Copyright (c) 2026, Mouniks and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class SalesOrder(Document):
    pass

    def validate(self):
        self.atleat_one_item_in_orders()
        self.calculate_total_amount()
        self.quantity_exceed_stocks()
        
        
    def atleat_one_item_in_orders(self):
        if not self.items:
            frappe.throw("Order must have at least 1 item.")

    def calculate_total_amount(self):
        total = 0
        for item in self.items:
            quantity = item.quantity or 0
            rate = item.rate or 0
            item.amount = quantity * rate
            total += item.amount
        self.amount = total
        
    def quantity_exceed_stocks(self):
        for item in self.items:
            actual_qty = frappe.db.get_value("Item",item.item,"stock_quantity")
            if item.quantity > actual_qty:
                frappe.throw("Quantity must not exceed available stock.")


@frappe.whitelist()
def get_all_confirm_oders(filters=None):
    confirmed_orders = frappe.get_all("Sales Order",filters={"status": "Confirmed"},pluck="name")
    result = []
    for order_name in confirmed_orders:
        doc = frappe.get_doc("Sales Order", order_name)
        result.append({
            "order": doc.name,
            "customer": doc.customer,
            "status":doc.status,
            "items": doc.items
        })
    return {"message":True,"data":result}


   