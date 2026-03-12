{
    'name': 'Hide Apps for Demo User',
    'version': '1.0',
    'category': 'Hidden',
    'summary': 'Sembunyikan menu Apps untuk user spesifik',
    'description': """
        Module khusus untuk menghapus hak akses Administration dari user Demo, 
        sehingga menu "Apps" dan "Settings" tidak muncul saat demo.
    """,
    'author': 'Server AI',
    'depends': ['base'],
    'data': [
        'security/demo_user_access.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
