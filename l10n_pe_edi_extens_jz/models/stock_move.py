from odoo import _, api, fields, models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    @api.depends('l10n_pe_edi_transport_type')
    def _compute_l10n_pe_edi_reason_for_transfer(self):
        """ We use a compute to avoid setting 01 where the delivery guide is not applied """
        for record in self:
            record.l10n_pe_edi_reason_for_transfer = record.l10n_pe_edi_reason_for_transfer or '13'

    @api.depends('move_line_ids.result_package_id',
                 'move_line_ids.result_package_id.shipping_weight', 'weight_bulk')
    def _compute_shipping_weight(self):

        res = super()._compute_shipping_weight()

        for picking in self:
            if picking.weight > 0:
                picking.shipping_weight = picking.weight
        return res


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
