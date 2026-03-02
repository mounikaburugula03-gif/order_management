# Copyright (c) 2026, Mouniks and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class SalesOrder(Document):
    pass

    def validate(self):
        self.check_items()
        self.calculate_total_amount()
        self.check_quantity()
        
        
    def check_items(self):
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
        
    def check_quantity(self):
        for item in self.items:
            print(item.item)
            actual_qty = frappe.db.get_value("Sales Order Item",{"item":item.item},["*"])
            print(actual_qty,"222222222")

            
        # total = 0
        # for item in self.items:
        #     quantity = item.quantity or 0
        #     rate = item.rate or 0
        #     item.amount = quantity * rate
        #     total += item.amount
        # self.amount = total
                
                # frappe.db.set_value("Advance Received", doc.name, {"cgst_amount": calculate_vale/2, "sgst_amount": calculate_vale/2})
    #             frappe.db.commit()
                # doc.cgst_amount = calculate_vale/2
                # doc.sgst_amount = calculate_vale/2
                # if method == "on_update":
                #     frappe.db.set_value("Advance Received", doc.name, {"cgst_amount": calculate_vale/2, "sgst_amount": calculate_vale/2})
                #     frappe.db.commit()
                
                # item.amount = item.quantity * item.rate
                # total += item.amount
                # self.total_amount = total
            
    # rate = int(doc.rate)
    #     if rate != 0:
    #         calculate_vale = (doc.taxable_amount*rate)/100
    #         doc.cgst_amount = calculate_vale/2
    #         doc.sgst_amount = calculate_vale/2
    #         if method == "on_update":
    #             frappe.db.set_value("Advance Received", doc.name, {"cgst_amount": calculate_vale/2, "sgst_amount": calculate_vale/2})
    #             frappe.db.commit()
    # def calculate_total(self):
    #     total = 0
    #     for item in self.items:
    #         item.amount = item.quantity * item.rate
    #         total += item.amount
    #     self.total_amount = total
    #     print(self.total_amount,"===================")


   