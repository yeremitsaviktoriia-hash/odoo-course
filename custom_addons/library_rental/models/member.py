from odoo import fields, models


class LibraryMember(models.Model):
    _name = 'library.member'
    _description = 'Library Member'

    _membership_number_unique = models.Constraint(
        'UNIQUE (membership_number)',
        'Membership number must be unique.',
    )
    _user_id_unique = models.Constraint(
        'UNIQUE (user_id)',
        'Цей обліковий запис Odoo уже прив’язано до іншого читача.',
    )

    name = fields.Char(required=True)
    membership_number = fields.Char(required=True)
    email = fields.Char()
    phone = fields.Char()
    user_id = fields.Many2one('res.users', string='Odoo User', ondelete='set null')
    loan_ids = fields.One2many('library.loan', 'member_id', string='Loans')
