# Copyright (c) 2026, Mouniks and contributors
# For license information, please see license.txt

import json
import re
import frappe
import traceback,sys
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
    try:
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
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        frappe.log_error("get_all_confirm_oders","line No:{}\n{}".format(exc_tb.tb_lineno,traceback.format_exc()))
        print(str(e))
        return{"success":False,"message":str(e)}




@frappe.whitelist()
def send_automatic_email(doc,method=None):
    frappe.log_error("Send Confirm Email")
    try:
        frappe.enqueue(
            send_email_when_order_is_confirmed,
            data=doc.as_dict(),
            queue="default",
            timeout=800000,
            event="Send Mail in Backgroundjob",
            job_name="Send Mail in Backgroundjob",
            now=True,
            is_async = True,
        )
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        frappe.log_error("send_automatic_email","line No:{}\n{}".format(exc_tb.tb_lineno,traceback.format_exc()))
        print(str(e))
        return{"success":False,"message":str(e)}
    


@frappe.whitelist()
def send_email_when_order_is_confirmed(data):
    frappe.log_error("Order is Confirmed")
    try:
        obj = {"email":""}
        if isinstance(data, str):
            data = json.loads(data)
        get_email_sender = frappe.db.get_list("Email Account",filters=[["default_outgoing","=",1]],fields=["email_id"],ignore_permissions=True)
        if len(get_email_sender) == 0:
            return{"success":False,"message":"Make one smtp as a defalut outgoing"}
        get_email_sender = get_email_sender[0]
        emailtemplate = frappe.db.get_value("Email Template", "Sales Order", [
                "subject", "response_html"], as_dict=True)
        if not emailtemplate:
            frappe.log_error("sales order confirm mail",
                "Sales Order template not found.")
            return {"success": False, "message": "Sales Order print format not found."}        
        sales_order_template = frappe.get_doc('Email Template',"Sales Order")
        doc = frappe.get_doc("Sales Order",data['name'])
        sales_doc = doc.as_dict()
        obj["val"] = sales_order_template
        if sales_order_template.response:
            obj["content"] = re.compile(r'<[^>]+>').sub('', sales_order_template.response)
        obj["sender"] = get_email_sender["email_id"]
        email_html_data = frappe.render_template(
            emailtemplate["response_html"], sales_doc)
        frappe.sendmail(
            recipients="mounika.b@caratred.com",
            subject=sales_order_template.subject,
            message=email_html_data,
            reference_doctype=data["doctype"],
            reference_name=data["name"],
            now=True)
        return {"success": True, "message": "Your email has been sent successfully."}
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        frappe.log_error("send_email_files","line No:{}\n{}".format(exc_tb.tb_lineno,traceback.format_exc()))
        print(str(e))
        return{"success":False,"message":str(e)}
        

   
   
@frappe.whitelist()
def add_email_templates():
    try:
        get_email_templates = frappe.db.get_values("Print Format",{"name":"Sales Order"},["name", "html"],as_dict=1)
        if frappe.db.exists("Email Template", get_email_templates[0]['name']):
            frappe.db.set_value("Email Template", get_email_templates[0]['name'], {
                "subject": get_email_templates[0]['name'], "response_html": get_email_templates[0]['html']})
        else:
            doc = frappe.get_doc({"doctype": "Email Template", "name": get_email_templates[0]['name'],
                                    "subject": get_email_templates[0]['name'], "use_html": 1, "response_html": get_email_templates[0]['html']})
            doc.insert(ignore_permissions=True)
        frappe.db.commit()
        return True
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        frappe.log_error("add_email_templates", "line No:{}\n{}".format(
            exc_tb.tb_lineno, traceback.format_exc()))
        return {"success": False, "message": str(e)}