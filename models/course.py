from odoo import models, fields,api

class Course(models.Model):
    _name = 'proj.course'
    _description = 'Course'

    name = fields.Char(string="Course Name", required=True)
    code = fields.Char(string="Course Code")

    student_ids = fields.One2many('proj.student', 'course_id', string="Students")