from odoo import models, fields

class ResPartner(models.Model):
    _inherit = "res.partner"

    customer_code = fields.Char(string="Customer Code")
    preferred_contact_time = fields.Selection(
        [
            ("morning", "Morning"),
            ("afternoon", "Afternoon"),
            ("evening", "Evening"),
        ],
        string="Preferred Contact Time",
    )
    is_vip = fields.Boolean(string="VIP Customer")
