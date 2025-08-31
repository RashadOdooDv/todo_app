from odoo import models, fields

class TodoTask(models.Model):
    _name = "todo.task"
    _description = "To-Do Task"

    name = fields.Char(string="Task", required=True)
    is_done = fields.Boolean(string="Done", default=False)
    active = fields.Boolean(string="Active", default=True)
