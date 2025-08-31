
{
    'name': 'To Do',
    'version': '1.0',
    'author': 'Mohamed Rashad',
    'depends': ['base'],
'data': [
    'security/ir.model.access.csv',
    'views/todo_view.xml',   # الأكشن والـ views
    'views/base_menu.xml',   # المينيو اللي بيستعمل الأكشن

    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}

