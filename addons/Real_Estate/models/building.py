from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Property(models.Model):
    _name='building'
    _description='Building Record'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'description'

    no = fields.Integer()
    code = fields.Char()
    description = fields.Text()
    active = fields.Boolean(default=True)