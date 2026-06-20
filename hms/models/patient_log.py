from odoo import models, fields

class HmsPatientLog(models.Model):
    _name = "hms.patient.log"
    _description = "Patient Log"

    patient_id = fields.Many2one("hms.patient", string="Patient")
    description = fields.Text(string="Description", required=True)
    
    created_by = fields.Many2one(
        "res.users", 
        string="Created By", 
        default=lambda self: self.env.user, 
        readonly=True
    )
    
    log_date = fields.Datetime(
        string="Log Date", 
        default=fields.Datetime.now, 
        readonly=True
    )