# cyber_awareness/__manifest__.py
{
    "name": "Cyber Awareness - Sessions",
    "version": "1.0.0",
    "summary": "Gestion des sessions de sensibilisation à la cybersécurité",
    "author": "Admin / Equipe",
    "website": "",
    "category": "Services/Training",
    "license": "LGPL-3",
    "depends": [
    "base",
    "contacts",
    "hr",
    "sale_management",
    "purchase",
    "mail",
    "portal",
    "website"
],

 "data": [
    "security/security.xml",
    "security/ir.model.access.csv",
    "views/trainer_views.xml",
    "views/material_views.xml",
    "views/session_views.xml",
    "views/menus_actions.xml",
    "views/portal_templates.xml",  # <--- ajout ici
    "reports/report_sensibilisation_templates.xml",
    "reports/report_sensibilisation_action.xml",
    "data/demo_data.xml"
],
    "demo": ["data/demo_data.xml"],
    "installable": True,
    "application": True,
}
