# -*- coding: utf-8 -*-
{
    "name": "Facturación electrónica para Perú",
    "summary": "Facturación electrónica para Perú",
    "description": """Facturación electrónica para Perú""",
    "author": "Jzolutions",
    "category": "Uncategorized",
    "version": "1.1",

    "depends": ["l10n_pe_edi","stock_delivery","l10n_pe_edi_stock"],
    "data": [
        "views/account_move.xml",
        "views/cron.xml",
        "views/res_company.xml",
        "views/stock_picking.xml"
    ],
    # 'uninstall_hook': 'uninstall_hook',
    #"external_dependencies": {"python": ["msal"]},
    "application": False,
    "installable": True,
    "auto_install": False,

}
