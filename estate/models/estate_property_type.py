from odoo import fields, models,api

class EstatepropertyType(models.Model):
    _name="estate.property.type"
    _description="Gayrimenkul Tipi Tablosu"

    name = fields.Char()

    _unique_type_name = models.Constraint(
        'UNIQUE(name)',
        'Gayrimenkul Tipi Tek Duze Olmalidir'
    )