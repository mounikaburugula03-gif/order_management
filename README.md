## Order Management

Order Management

#### License

MIT

This API fetches all Confirmed Sales Orders along with their child records.
Method : GET
Endpoint: "/api/method/order_management.order_management.doctype.sales_order.sales_order.get_all_confirm_orders"
payload={
    "filters": [["status","=","Confirmed"]] # pass any filters you want
}


This API Send Email in BackgroundJobs. When an order is confirmed then will method will run (on_update) in hooks
Method : GET
Endpoint":"/api/method/order_management.order_management.doctype.sales_order.sales_order.send_automatic_email
To send mail SMTP also need


Worksflows:
Create the workflow as im sharing the screenshot in the path
/apps/order_management/workflow.png

