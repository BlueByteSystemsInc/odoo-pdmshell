{
    'name': 'SOLIDWORKS PDM Connector',
    'summary': 'PDMShell setup and engineering records for SOLIDWORKS PDM Professional',
    'version': '19.0.0.1.0',
    'category': 'Manufacturing',
    'author': 'Blue Byte Systems Inc.',
    'license': 'Other proprietary',
    'depends': ['web', 'mrp'],
    'data': ['views/menus.xml'],
    'images': ['static/description/preview_screenshot.png'],
    'assets': {'web.assets_backend': [
        'pdmshell_bridge/static/src/companion.js',
        'pdmshell_bridge/static/src/companion.xml',
    ]},
    'application': True,
    'installable': True,
    'auto_install': False,
}
