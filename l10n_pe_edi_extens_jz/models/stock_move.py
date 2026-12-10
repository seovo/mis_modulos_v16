from odoo import _, api, fields, models

class ResCompany(models.Model):
    _inherit = 'stock.move'
    unit_weight_jz = fields.Float(string="Peso Unitario")