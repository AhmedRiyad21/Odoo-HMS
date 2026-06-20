{
    'name': 'ITI Hospital Management',
    'version': '16.0.1.0.0',
    'summary': 'App for managing hospital patients data',
    'author': 'Ahmed',
    'depends': ['base', 'web', 'crm'], 
    'data': [
        'security/res_groups.xml',
        'security/ir.model.access.csv',
        'views/department_views.xml',
        'views/doctor_views.xml',
        'views/patient_views.xml',
        'views/crm_customer_views.xml',
        'report/report_action.xml',
        'report/report_template.xml',
    ],
    'installable': True,
    'application': True,
}