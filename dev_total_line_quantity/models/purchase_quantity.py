# -*- coding: utf-8 -*-
##############################################################################
#
#    OpenERP, Open Source Management Solution
#    Copyright (C) 2015 DevIntelle Consulting Service Pvt.Ltd (<http://www.devintellecs.com>).
#
#    For Module Support : devintelle@gmail.com  or Skype : devintelle
#
##############################################################################

from odoo import fields, models, api

class PurchaseQuantity(models.Model):
    _inherit = ['purchase.order']
    
    def pur_ordered_total_amount(self):
        for rs in self:
            sumqty = 0
            for line in rs.order_line:
                sumqty += line.product_qty
        rs.ordered_quantity = sumqty

    def pur_received_total_amount(self):
        for rs in self:
            sumqty = 0
            for line in rs.order_line:
                sumqty += line.qty_received
        rs.received_quantity = sumqty 
    
    def pur_billed_total_amount(self):
        for rs in self:
            sumqty = 0
            for line in rs.order_line:
                sumqty += line.qty_invoiced
        rs.billed_quantity = sumqty 
    
    ordered_quantity = fields.Float(string="Total Quantity", compute="pur_ordered_total_amount")
    received_quantity =fields.Float(string="Received Quantity", compute="pur_received_total_amount")
    billed_quantity = fields.Float(string="Billed Quantity",compute="pur_billed_total_amount")
    
# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:



