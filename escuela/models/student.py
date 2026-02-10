import base64
from odoo import modules
from odoo import models, fields

class SchoolStudent(models.Model):
    _name = 'school.student'
    _description = 'Estudiante'
    
    # Nombre y Apellido
    name = fields.Char(string='Nombre', required=True)
    surname = fields.Char(string='Apellido')
    
    # Imagen (Odoo la redimensiona automáticamente si usas fields.Image)
    image = fields.Image(
        string='Foto', 
        max_width=128, 
        max_height=128
    )
    
    # Datos numéricos y fechas
    student_age = fields.Integer(string='Edad')
    student_day_of_birth = fields.Date(string='Fecha de nacimiento')
    
    # Selectores (Listas desplegables)
    student_gender = fields.Selection(
        selection=[
            ('m', 'Male'), 
            ('f', 'Female'), 
            ('o', 'Other')
        ], 
        string='Género'
    )
    
    student_blood_group = fields.Selection(
        selection=[
            ('A+', 'A+ve'), ('B+', 'B+ve'), ('O+', 'O+ve'), ('AB+', 'AB+ve'),
            ('A-', 'A-ve'), ('B-', 'B-ve'), ('O-', 'O-ve'), ('AB-', 'AB-ve')
        ],
        string='Grupo Sanguíneo'
    )