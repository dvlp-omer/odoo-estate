# odoo-estate

Odoo için basit bir emlak yönetimi ("Real Estate") modülü. Mülkleri, mülk tiplerini, etiketleri ve mülklere verilen teklifleri kaydetmeye yarar.

Bu modül bir Odoo etkinliğinde, Odoo'nun resmî geliştirici eğitim serisi ("Server Framework 101", Real Estate örneği) adım adım izlenerek yazıldı. Özgün bir tasarım değil; eğitim serisinin bir uygulamasıdır ve seri tamamlanmamıştır.

## İçerik

Modül dört model tanımlar:

| Model | Açıklama |
|---|---|
| `estate.property` | Mülk: ad, açıklama, müsaitlik tarihi, beklenen ve satış fiyatı, yatak odası sayısı, yaşam alanı, bahçe ve bahçe alanı, toplam alan (yaşam alanı + bahçe alanı olarak hesaplanır), tip, etiketler, alıcı, emlakçı, teklifler ve durum |
| `estate.property.type` | Mülk tipi (adı benzersiz olmalı) |
| `estate.property.tag` | Renk alanı olan etiket |
| `estate.property.offer` | Bir mülke bir müşterinin verdiği fiyat teklifi |

Kodda bulunan davranışlar:

- Mülk formunda **Sat** ve **İptal Et** düğmeleri. İptal edilmiş mülk satılamaz, satılmış mülk iptal edilemez.
- Teklif listesinde **Kabul Et** ve **Reddet** düğmeleri. Kabul edilen teklif, mülkün alıcısını ve satış fiyatını doldurur ve durumunu "Teklif Kabul Edildi" yapar. Kabul edilmiş teklif reddedilemez.
- Kısıtlar: beklenen fiyat ve teklif fiyatı 0'dan büyük olmalı; satış fiyatı negatif olamaz ve sıfır değilse beklenen fiyatın %90'ının altına düşemez.
- "Real Estate" menüsü altında mülkler, mülk tipleri ve etiketler için liste ve form ekranları.

Arayüz metinleri ve hata mesajları Türkçedir.

## Odoo sürümü

`__manifest__.py` içinde sürüm belirtilmemiştir. Kod, Odoo 19 ile gelen `models.Constraint` API'sini ve `<list>` görünüm etiketini kullandığı için **Odoo 19** içindir; daha eski sürümlerde kurulmaz.

Bağımlılık: yalnızca `base`.

## Kurulum

1. Bu depoyu klonlayın:
   ```
   git clone https://github.com/dvlp-omer/odoo-estate.git
   ```
2. Depo klasörünü (`estate/` klasörünü içeren `odoo-estate/` klasörünü) Odoo yapılandırmanızdaki `addons_path` değerine ekleyin, örneğin:
   ```
   addons_path = /yol/odoo/addons,/yol/odoo-estate
   ```
3. Odoo'yu yeniden başlatın.
4. Geliştirici modunu açın, **Uygulamalar** ekranında **Uygulama Listesini Güncelle**'ye tıklayın.
5. "Real Estate" uygulamasını bulup **Etkinleştir / Kur**'a tıklayın.

## Klasör yapısı

```
odoo-estate/
├── estate/
│   ├── __init__.py
│   ├── __manifest__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── estate_property.py
│   │   ├── estate_property_offer.py
│   │   ├── estate_property_tag.py
│   │   └── estate_property_type.py
│   ├── security/
│   │   └── ir.model.access.csv
│   └── views/
│       ├── estate_menus.xml
│       ├── estate_property_offer_views.xml
│       ├── estate_property_tag_views.xml
│       ├── estate_property_type_views.xml
│       ├── estate_property_views.xml
│       └── res_users_views.xml
├── LICENSE
└── README.md
```

`views/res_users_views.xml` manifest'te listelenmediği için yüklenmez; eğitimin henüz tamamlanmamış bir adımına aittir.

## Lisans

LGPL-3.0 (bkz. [LICENSE](LICENSE)). Manifest'te `license` alanı yoktur; Odoo bu durumda modülü LGPL-3 kabul eder.
