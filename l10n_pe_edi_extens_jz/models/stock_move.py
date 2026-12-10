from odoo import _, api, fields, models

class ResCompany(models.Model):
    _inherit = 'stock.move'
    unit_weight_jz = fields.Float(string="Peso Unitario")

    @api.depends('move_line_ids.result_package_id',
                 'move_line_ids.unit_weight_jz',
                 'move_line_ids.result_package_id.shipping_weight', 'weight_bulk')
    def _compute_shipping_weight(self):

        for picking in self:

            # if shipping weight is not assigned => default to calculated product weight
            picking.shipping_weight = (
                    picking.weight_bulk +
                    sum(pack.shipping_weight or (pack.with_context(picking_id=picking.id).unit_weight_jz  or pack.with_context(picking_id=picking.id).weight) for pack in
                        picking.package_ids.sudo())
            )

        return res

    @api.depends('product_id', 'product_uom_qty', 'product_uom','unit_weight_jz')
    def _cal_move_weight(self):
        res = super()._cal_move_weight()
        moves_with_weight = self.filtered(lambda moves: moves.unit_weight_jz > 0.00)
        for move in moves_with_weight:
            move.weight = (move.product_qty * move.unit_weight_jz)
        #(self - moves_with_weight).weight = 0
        return res
