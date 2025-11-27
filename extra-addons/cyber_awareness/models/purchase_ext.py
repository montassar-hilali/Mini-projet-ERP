# cyber_awareness/models/purchase_ext.py
from odoo import models, fields

class PurchaseOrderExt(models.Model):
    _inherit = "purchase.order"

    x_session_id = fields.Many2one('cyber.session', string="Session liée")
