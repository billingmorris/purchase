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

class SaleQuantity(models.Model):
    _inherit = 'sale.order'
    
    def ordered_total_amount(self):
        for rs in self:
            sumqty = 0
            for line in rs.order_line:
                sumqty += line.product_uom_qty
        rs.ordered_quantity = sumqty    
    
    def delivered_total_amount(self):
        for rs in self:
            sumqty = 0
            for line in rs.order_line:
                sumqty += line.qty_delivered
        rs.delivered_quantity = sumqty 
    
    def invoiced_total_amount(self):
        for rs in self:
            sumqty = 0
            for line in rs.order_line:
                sumqty += line.qty_invoiced
        rs.invoiced_quantity = sumqty 
            
    ordered_quantity = fields.Float(string="Total Quantity",compute='ordered_total_amount')
    delivered_quantity = fields.Float(string="Delivered Quantity",compute='delivered_total_amount')
    invoiced_quantity = fields.Float(string="Invoiced Quantity", compute='invoiced_total_amount')
    

# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:



