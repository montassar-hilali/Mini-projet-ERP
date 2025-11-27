# cyber_awareness/models/session.py
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class CyberSession(models.Model):
    _name = "cyber.session"
    _description = "Session de sensibilisation cybersécurité"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = "date desc"

    name = fields.Char(string="Titre", required=True, tracking=True)
    partner_id = fields.Many2one('res.partner', string="Client", tracking=True)
    date = fields.Datetime(string="Date et heure", required=True, default=fields.Datetime.now)
    duration = fields.Float(string="Durée (h)", default=2.0)
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('planned', 'Planifiée'),
        ('confirmed', 'Confirmée'),
        ('done', 'Réalisée'),
        ('cancel', 'Annulée'),
    ], string="Statut", default='draft', tracking=True)
    trainer_id = fields.Many2one('cyber.trainer', string="Formateur")
    participant_ids = fields.Many2many('cyber.participant', string="Participants")
    material_ids = fields.Many2many('cyber.material', string="Matériel")
    feedback = fields.Text(string="Retour global")
    maturity_level = fields.Selection([('low','Faible'),('medium','Moyen'),('high','Élevé')], string="Niveau de maturité")
    sale_order_id = fields.Many2one('sale.order', string="Commande associée")
    purchase_request_ids = fields.One2many('purchase.order', 'x_session_id', string="Achats liés")

    notes = fields.Html(string="Notes")

    @api.model
    def create(self, vals):
        rec = super().create(vals)
        # Exemple : créer une activité pour le responsable si session planifiée automatiquement
        return rec

    def action_planifier(self):
        for s in self:
            s.state = 'planned'
            # Créer une activité sur le responsable du s.env.user (simple exemple)
            try:
                s.activity_schedule(
                    'mail.mail_activity_data_todo',
                    user_id=self.env.user.id,
                    note=_("Session planifiée: %s" % s.name)
                )
            except Exception:
                # ne doit pas casser si config mail/activities non présente
                pass

    def action_confirm(self):
        self.write({'state': 'confirmed'})

    def action_done(self):
        self.write({'state': 'done'})

    def action_cancel(self):
        self.write({'state': 'cancel'})

    def action_request_material(self):
        """Crée une commande d'achat (draft) par matériel nécessaire et lie la PO à la session."""
        Purchase = self.env['purchase.order']
        Partner = self.env['res.partner']
        # Cherche un fournisseur existant, sinon partner False
        supplier = Partner.search([('supplier_rank', '>', 0)], limit=1)
        for s in self:
            if not s.material_ids:
                continue
            # création d'une PO agrégée (un PO pour la session)
            po_vals = {
                'partner_id': supplier.id if supplier else False,
                'date_order': fields.Datetime.now(),
                'origin': s.name,
                'x_session_id': s.id,
            }
            po = Purchase.create(po_vals)
            # Optionnel: ajouter des lignes minimalistes si on veut (non obligatoire)
            # Laisser la suite de traitement aux utilisateurs achats
            # Lier la PO à la session via relation one2many
            # s.purchase_request_ids = [(4, po.id)]  # déjà géré par x_session_id inverse
        return True

    @api.constrains('date')
    def _check_date(self):
        for rec in self:
            if rec.date and rec.date < fields.Datetime.now():
                # On autorise mais on avertit (ou lever erreur selon besoin)
                # raise ValidationError(_("La date de la session est dans le passé."))
                pass
