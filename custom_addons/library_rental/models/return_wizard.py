from odoo import _, api, fields, models
from odoo.exceptions import UserError

from .copy import COPY_CONDITIONS


class LibraryReturnWizard(models.TransientModel):
    _name = 'library.return.wizard'
    _description = 'Library Loan Return Wizard'

    loan_id = fields.Many2one('library.loan', required=True, ondelete='cascade')
    condition_on_return = fields.Selection(COPY_CONDITIONS, required=True)
    notes = fields.Text()

    @api.model
    def default_get(self, fields_list):
        defaults = super().default_get(fields_list)
        context = self.env.context
        if 'loan_id' in fields_list and context.get('active_model') == 'library.loan':
            if active_id := context.get('active_id'):
                defaults['loan_id'] = active_id
        return defaults

    def action_confirm(self):
        self.ensure_one()
        loan = self.loan_id
        if loan.state != 'active':
            raise UserError(_('Оформити повернення можна лише для активної видачі.'))

        loan.write({
            'state': 'returned',
            'return_date': fields.Date.today(),
        })
        loan.copy_id.condition = self.condition_on_return
        return {'type': 'ir.actions.act_window_close'}
