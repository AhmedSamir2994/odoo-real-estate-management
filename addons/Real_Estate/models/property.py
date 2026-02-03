from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Property(models.Model):
    _name='property'
    _description='Property'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(required=1, default='New', size=10)
    description = fields.Text()
    image = fields.Image("Image")
    postcode = fields.Char(required=1)
    date_availability = fields.Date(tracking=1)
    expected_selling_date = fields.Date(tracking=1)
    is_late = fields.Boolean()
    expected_price = fields.Float(digits=(0, 5))
    selling_price =fields.Float(digits=(0, 5))
    diff = fields.Float(compute='_compute_diff')
    bedrooms = fields.Integer()
    facades = fields.Boolean()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    garden_orientation = fields.Selection([
        ('north','North'),
        ('south','South'),
        ('east','East'),
        ('west','West')
    ], default='north')
    owner_id = fields.Many2one('owner')
    owner_address = fields.Text(related='owner_id.address')
    owner_phone = fields.Char(related='owner_id.phone')
    tag_ids = fields.Many2many(
        'property',
        'property_tag_rel',
        'property_id',
        'tag_id',
        string='Tags'
    )
    state = fields.Selection([
        ('draft','Draft'),
        ('pending','Pending'),
        ('sold','Sold'),
        ('closed','Closed'),
    ], default='draft')
    _sql_constraints =[
        ('unique_name', 'unique(name)', 'This name is exist!')
    ]
    line_ids = fields.One2many('property.line', 'property_id')

    # @api.model_create_multi
    # def create(self,vals):
    #     res = super(Property,self).create(vals)
    #     #logic
    #     return res


    @api.constrains('bedrooms')
    def _check_bedrooms_greater_zero(self):
        for rec in self:
            if rec.bedrooms == 0:
                raise ValidationError("please enter number of bedrooms")

    def action_draft(self):
        for rec in self:
            rec.state= 'draft'
    def action_pending(self):
        for rec in self:
            rec.state= 'pending'
    def action_sold(self):
        for rec in self:
            rec.state= 'sold'
    def action_closed(self):
        for rec in self:
            rec.state= 'closed'

    def check_expected_selling_date(self):
        property_ids= self.search([])
        for rec in property_ids:
            if rec.expected_selling_date and rec.expected_selling_date > fields.date.today():
                rec.is_late = True


    def _compute_diff(self):
        for rec in self:
            rec.diff = rec.expected_price - rec.selling_price
            return {
                'warning':{'title':'warning', 'message':'negative value.', 'type':'notification'}
            }
class PropertyLine(models.Model):
    _name='property.line'

    property_id = fields.Many2one('property')
    area = fields.Float()
    description = fields.Text()



