# cyber_awareness/models/trainer.py
from odoo import models, fields, api

class CyberTrainer(models.Model):
    _name = "cyber.trainer"
    _description = "Formateur cybersécurité"

    name = fields.Char(required=True)
    user_id = fields.Many2one('res.users', string="Compte Odoo")
    phone = fields.Char()
    email = fields.Char()
    skills = fields.Text()
    session_count = fields.Integer(string="Sessions réalisées", compute="_compute_count")

    def _compute_count(self):
        for r in self:
            r.session_count = self.env['cyber.session'].search_count([('trainer_id','=',r.id)])
