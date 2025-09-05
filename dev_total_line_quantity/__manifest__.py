# -*- coding: utf-8 -*-
##############################################################################
#
#    OpenERP, Open Source Management Solution
#    Copyright (C) 2015 DevIntelle Consulting Service Pvt.Ltd (<http://www.devintellecs.com>).
#
#    For Module Support : devintelle@gmail.com  or Skype : devintelle
#
##############################################################################

{
    'name': 'Total Quantity - Sale, Purchase Line Quantity',
    'version': '14.0.1.0',
    'sequence': 1,
    'category': 'Sales',
    'description':
        """
        This Module add below functionality into odoo

        1.Total Line Quantity\n
odoo Total Quantity - Sale, Purchase Line Quantity

This Odoo application will show Total Quantities into the Sale Order and Purchase Order. it will show total quantity. Delivered quantity, Invoiced quantity on sale order screen and it will show total quantity, shipment quantity and Billed quantity on Purchase order screen view.

Key Features
Show Total Quantity into Sale Order
Show Delivered Quantity into Sale Order
Show Invoiced Quantity into Sale Order
Show Total Quantity into Purchase Order
Show Received Quantity into Purchase Order
Show Billed Quantity into Purchase Order
Note : Only user with View Total Quantity on Sale Order can access these Total quantities on Sale Order
Note : Only user with View Total Quantity on Purchase Order can access these Total quantities on Purchase Order

Allow user to access of Total Quantities on Sale Order
Total Quantities on Sale Order
Allow user to access of Total Quantities on Purchase Order
Total Quantities on Purchase Order

odoo app show Total Quantity on sale and purchase order,quantity on sale, sale total quantity, purchase quantity, purchase total quantity, sale delivered quantity, sale invoiced quantity, purchase shipment quantity, purchase billed quantity, sale line quantity, purchase line quantity, sale product quantity, purchase product quantity, total quantity sale, total quantity purchase


    """,
    'summary': 'odoo app show Total Quantity on sale and purchase order,quantity on sale, sale total quantity, purchase quantity, purchase total quantity, sale delivered quantity, sale invoiced quantity, purchase shipment quantity, purchase billed quantity, sale line quantity, purchase line quantity, sale product quantity, purchase product quantity, total quantity sale, total quantity purchase',
    'depends': ['sale','purchase', 'stock'],
    'data': [
        'security/security.xml',
        'views/sale_view_quantity.xml',
        'views/purchase_view_quantity.xml',       
        ],
    'demo': [],
    'test': [],
    'css': [],
    'qweb': [],
    'js': [],
    'images': ['images/main_screenshot.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
    
    # author and support Details =============#
    'author': 'DevIntelle Consulting Service Pvt.Ltd',
    'website': 'http://www.devintellecs.com',    
    'maintainer': 'DevIntelle Consulting Service Pvt.Ltd', 
    'support': 'devintelle@gmail.com',
    'price':10.0,
    'currency':'EUR',
    #'live_test_url':'https://youtu.be/A5kEBboAh_k',
}

# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
