from odoo import api, fields, models , _
from odoo.exceptions import ValidationError

values_marital = {
            'single': 'Soltero' ,
            'married' : 'Casado' ,
            'cohabitant' : 'Conviviente Legal' ,
            'widower' : 'Viudo' ,
            'divorced' : 'Divorciado'
        }

class ResPartner(models.Model):
    _inherit = 'res.partner'
    marital = fields.Selection(list(values_marital.items()), string='Estado Civil',  tracking=True )

    @api.model
    def create(self,values):
        if 'vat' in values:

            if not values['vat']:
                raise ValidationError('Es obligatorio DNI/RUC')

            exist_vat = self.env['res.partner'].search([('vat','=',values['vat'])])
            if exist_vat:
                raise ValidationError('YA EXISTE UN CLIENTE CON LA IDENTIFICACION '+values['vat'])
        else:
            if not 'parent_id' in values:
                raise ValidationError('Es obligatorio DNI/RUC')
            else:
                if not values['parent_id']:
                    raise ValidationError('Es obligatorio DNI/RUC')


        res = super().create(values)
        return res

    def get_values_marital(self):
        return values_marital

    def get_array_marital(self):
        return list(self.get_values_marital().items())



    '''

    @api.model
    def _name_search(self, name='', args=None, operator='ilike', limit=100, name_get_uid=None):

        res = super(ResPartner, self)._name_search(name=name, args=args, operator=operator, limit=limit,
                                                        name_get_uid=name_get_uid)

        if not res:
            product_ids = self._search([('vat', 'ilike', name)], limit=limit,
                                       access_rights_uid=name_get_uid)
            return models.lazy_name_get(self.browse(product_ids).with_user(name_get_uid))

        return res
        
    '''

