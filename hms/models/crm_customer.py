from odoo import models, fields, api
from odoo.exceptions import ValidationError

class ResPartnerInherit(models.Model):
    _inherit = 'res.partner'

    related_patient_id = fields.Many2one('hms.patient', string='Related Patient')

    @api.constrains('related_patient_id')
    def _check_patient_email_duplication(self):
        for rec in self:
            if rec.related_patient_id and rec.related_patient_id.email:
                matched_customer = self.search([
                    ('related_patient_id.email', '=', rec.related_patient_id.email),
                    ('id', '!=', rec.id)
                ])
                if matched_customer:
                    raise ValidationError("Sorry, the email of the related patient is already linked to another customer. Please choose a different patient or update the patient's email address.")