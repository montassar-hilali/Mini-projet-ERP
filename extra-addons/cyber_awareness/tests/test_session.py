# cyber_awareness/tests/test_session.py
from odoo.tests.common import TransactionCase
from datetime import datetime, timedelta

class TestCyberSession(TransactionCase):

    def setUp(self):
        super(TestCyberSession, self).setUp()
        self.Session = self.env['cyber.session']
        self.Trainer = self.env['cyber.trainer']
        self.Participant = self.env['cyber.participant']
        self.Material = self.env['cyber.material']

    def test_create_and_state_flow(self):
        trainer = self.Trainer.create({'name': 'Test Trainer'})
        participant = self.Participant.create({'name': 'Test Participant'})
        material = self.Material.create({'name': 'Test Guide'})
        d = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d 09:00:00')
        session = self.Session.create({
            'name': 'Test Session',
            'date': d,
            'duration': 1.5,
            'trainer_id': trainer.id,
        })
        self.assertEqual(session.state, 'draft')
        session.action_planifier()
        self.assertEqual(session.state, 'planned')
        session.action_confirm()
        self.assertEqual(session.state, 'confirmed')
        session.action_done()
        self.assertEqual(session.state, 'done')
