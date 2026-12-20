from odoo import fields, models
from odoo.exceptions import UserError

class EstatePropertyOffer(models.Model):
    _name="estate.property.offer"
    _description="Gayrimenkul Teklif Tablosu"


    price = fields.Float()
    partner_id = fields.Many2one("res.partner")
    property_id = fields.Many2one("estate.property")
    status = fields.Selection(
        selection=[('accepted','Kabul Edildi'),('refused','Reddedildi')]
    )

    #ben seninn evine 15 milyon tl teklif veriyorum 


    def refuse_offer(self):
        for record in self:
            if record.status == 'accepted':
                raise UserError("Kabul edilmis Teklifi Reddedemezsin")
            else:
                record.status = 'refused'


    #accept_offer fonksiyonunu yaz

    def accept_offer(self):
        for record in self:
            if self.property_id.state =='offer_accepted':
                raise UserError("Bu gayrimenkulun zaten kabul edilmiş teklifi var,başka kapıya kardes.")
            record.status ='accepted'
            record.property_id.write({
                "buyer_id": record.partner_id.id,
                "selling_price": record.price,
                "state": "offer_accepted",
            })

    #teklif fiyati 0 dan buyuk olmali 
    
    _check_offer_price = models.Constraint(
            'CHECK(price > 0)',
            'Teklif Fiyati 0 dan buyuk olmali'
        )