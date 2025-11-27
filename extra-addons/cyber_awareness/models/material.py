# cyber_awareness/models/material.py
from odoo import models, fields

class CyberMaterial(models.Model):
    _name = "cyber.material"
    _description = "Matériel pédagogique"

    name = fields.Char(required=True)
    type = fields.Selection([('doc','Document'),('media','Multimédia'),('kit','Kit')], default='doc')
    qty = fields.Integer(string="Quantité en stock", default=0)
    description = fields.Text()
