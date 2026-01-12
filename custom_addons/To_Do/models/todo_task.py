from odoo import models, fields

class TodoTask(models.Model):

  _name = 'todo.task'
  name = fields.Char('Task Name',required=1)
  due_date = fields.Date(required=1)
  description = fields.Text(required=1)
  assign_to = fields.Many2one(
    'res.partner',
    string='Assigned To',
    ondelete='set null'
  )


  state = fields.Selection([
    ('new', 'New'),
    ('in_progress', 'In Progress'),
    ('completed', 'Completed'),
  ], default='new')


  def action_new(self):
    for rec in self:
     print("inside new action")
     rec.state = 'new'


  def action_in_progress(self):
    for rec in self:
     print("inside in_progress action")
     rec.state = 'in_progress'


  def action_completed(self):
    for rec in self:
      print("inside completed action")
      rec.state = 'completed'
