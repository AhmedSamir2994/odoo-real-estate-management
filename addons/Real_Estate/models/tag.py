from odoo import models, fields

class Owner(models.Model):
    _name='tag'

    name = fields.Char(required=1)
    property_ids = fields.Many2many(
        'property',
        'property_tag_rel',
        'tag_id',
        'property_id',
        string='Property')