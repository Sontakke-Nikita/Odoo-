from odoo import fields,api,models
from datetime import date
from odoo.exceptions import  ValidationError

class Student(models.Model):
    _name = 'proj.student'
    _description = 'Student data'

    name = fields.Char(string="Student Name", required=True)
    roll_number = fields.Char(string="Roll Number", required=True)
    date_of_birth = fields.Date(string="Date of Birth")
    age = fields.Integer(string="Age", compute="_compute_age", store=True)
    gender = fields.Selection([
            ('male', 'Male'),
            ('female', 'Female')
        ], string="Gender")

    course_id = fields.Many2one('school.course', string="Course")

    _sql_constraints = [
            ('unique_roll_number', 'unique(roll_number)', 'Roll Number must be unique!')
        ]

    @api.model
    def create(self, vals):
        print("Student Create Called")

        if vals.get('name') == 'Test':
            raise ValidationError("You cannot create student with name Test")

        record = super(Student, self).create(vals)
        return record
    # READ
    def search(self, domain, offset=0, limit=None, order=None):
        print("Search Called")
        return super(Student, self).search(domain, offset=offset, limit=limit, order=order)
    # UPDATE
    def write(self, vals):
        print("Write Called")

        if 'roll_number' in vals and not vals.get('roll_number'):
            raise ValidationError("Roll Number cannot be empty!")

        return super(Student, self).write(vals)
    # DELETE
    def unlink(self):
        print("Delete Called")

        for rec in self:
            if rec.name == "Admin":
                raise ValidationError("You cannot delete Admin student")

        return super(Student, self).unlink()

    @api.depends('date_of_birth')
    def _compute_age(self):
        for rec in self:
            if rec.date_of_birth:
                today = date.today()
                rec.age = today.year - rec.date_of_birth.year
            else:
                    rec.age = 0
