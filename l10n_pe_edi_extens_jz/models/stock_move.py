from odoo import _, api, fields, models

class ResCompany(models.Model):
    _inherit = 'stock.move'
    unit_weight_jz = fields.Float(string="Peso Unitario")

    @api.depends('product_id', 'product_uom_qty', 'product_uom','unit_weight_jz')
    def _cal_move_weight(self):
        res = super()._cal_move_weight()
        moves_with_weight = self.filtered(lambda moves: moves.unit_weight_jz > 0.00)
        for move in moves_with_weight:
            move.weight = (move.product_qty * move.unit_weight_jz)
        #(self - moves_with_weight).weight = 0
        return res
