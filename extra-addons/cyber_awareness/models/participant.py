# cyber_awareness/models/participant.py
from odoo import models, fields

class CyberParticipant(models.Model):
    _name = "cyber.participant"
    _description = "Participant à une session"

    name = fields.Char(required=True)
    email = fields.Char()
    partner_id = fields.Many2one('res.partner', string="Entreprise (optionnel)")
    presence = fields.Boolean(string="Présent", default=False)
    score = fields.Float(string="Score évaluation")
