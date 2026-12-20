"""Contenu du site vitrine.

PROVISOIRE : textes rédigés à partir des usages du marché, en attendant les informations de NETSUP.
Toute valeur marquée « À COMPLÉTER » doit être remplacée avant la mise en ligne publique.
Seuls les chiffres de la section « chiffres » viennent de la spécification fonctionnelle V1.1.
"""

ENTREPRISE = {
    "nom": "NETSUP",
    "accroche": "Nettoyage et entretien professionnels de vos locaux",
    "description": (
        "NETSUP assure le nettoyage et l'entretien des bureaux, commerces et établissements "
        "avec des équipes formées, encadrées et contrôlées sur le terrain."
    ),
    "ville": "Bamako, Mali",
    # À COMPLÉTER : coordonnées réelles
    "telephone": "+223 00 00 00 00",
    "email": "contact@netsup.example",
    "adresse": "Adresse à compléter, Bamako",
    "horaires": "Du lundi au samedi, de 8 h à 18 h",
}

SERVICES = [
    {
        "icone": "building-2",
        "titre": "Bureaux et sièges",
        "texte": "Entretien quotidien ou hebdomadaire des espaces de travail, sanitaires et parties communes.",
    },
    {
        "icone": "store",
        "titre": "Commerces et lieux publics",
        "texte": "Banques, agences, hôtels et boutiques : des locaux propres avant l'arrivée de vos clients.",
    },
    {
        "icone": "hospital",
        "titre": "Établissements de santé",
        "texte": "Cliniques et cabinets : nettoyage et désinfection adaptés aux exigences d'hygiène.",
    },
    {
        "icone": "hard-hat",
        "titre": "Après travaux",
        "texte": "Remise en état complète de vos locaux à la fin d'un chantier ou d'un aménagement.",
    },
    {
        "icone": "app-window",
        "titre": "Vitrerie",
        "texte": "Nettoyage des vitres, baies et façades vitrées accessibles.",
    },
    {
        "icone": "sparkles",
        "titre": "Interventions ponctuelles",
        "texte": "Grand nettoyage, préparation d'un évènement ou remise en état avant une visite.",
    },
]

# Chiffres tirés de la spécification fonctionnelle V1.1
CHIFFRES = [
    {"valeur": "200+", "libelle": "sites entretenus"},
    {"valeur": "2", "libelle": "contrôles qualité par site et par semaine"},
    {"valeur": "1", "libelle": "superviseur attitré pour chaque site"},
]

ENGAGEMENTS = [
    {
        "icone": "user-check",
        "titre": "Des équipes encadrées",
        "texte": "Chaque site a un superviseur attitré qui suit l'équipe et la présence des agents.",
    },
    {
        "icone": "clipboard-check",
        "titre": "Des contrôles réguliers",
        "texte": "Visites de contrôle sur place, avec évaluation de la qualité et suivi des incidents.",
    },
    {
        "icone": "chart-column",
        "titre": "Un suivi transparent",
        "texte": "La qualité de la prestation est mesurée et partagée avec vous.",
    },
]

ETAPES = [
    {"titre": "Vous décrivez votre besoin", "texte": "Par le formulaire de devis ou par téléphone."},
    {"titre": "Nous visitons vos locaux", "texte": "Pour évaluer la surface, la fréquence et les contraintes."},
    {"titre": "Vous recevez votre devis", "texte": "Une proposition claire, adaptée à votre budget."},
]
