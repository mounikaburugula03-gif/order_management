## Order Management

Order Management

#### License

MIT

Installation:

bench new-app order_management    # create new app
bench new-site order_management   # create new site
bench --site order_management install-app order_management # install app to that site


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
Create the workflow as im sharing the screenshot in the metioned path
/apps/order_management/workflow.png
