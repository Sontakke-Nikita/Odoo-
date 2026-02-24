from odoo import fields, models

class AccountMove(models.Model):
    _inherit = "account.move"

    # appointment_id = fields.Many2one(
    #     'proj.student',
    #     string="Appointment"
    # )

    apt_id = fields.Many2one('proj.student', string="Apt id")