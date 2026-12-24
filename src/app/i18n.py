"""All the texts of the dashboard, in French and in English."""

LANGUAGES = {"fr": "FR", "en": "EN"}

TEXTS = {
    "title": {
        "fr": "Les banques françaises face au CAC 40",
        "en": "French banks versus the CAC 40",
    },
    "subtitle": {
        "fr": "BNP Paribas et Société Générale comparées à leur indice de référence",
        "en": "BNP Paribas and Société Générale compared with their benchmark",
    },
    # Controls
    "period": {"fr": "Période", "en": "Period"},
    "metric": {"fr": "Mesure", "en": "Metric"},
    "source": {"fr": "Données", "en": "Data"},
    "refresh": {"fr": "Actualiser", "en": "Refresh"},
    "period_1M": {"fr": "1 mois", "en": "1 month"},
    "period_3M": {"fr": "3 mois", "en": "3 months"},
    "period_6M": {"fr": "6 mois", "en": "6 months"},
    "period_1Y": {"fr": "1 an", "en": "1 year"},
    "metric_base_100": {"fr": "Base 100", "en": "Base 100"},
    "metric_performance": {"fr": "Performance", "en": "Performance"},
    "metric_gap": {"fr": "Écart avec l'indice", "en": "Gap with the index"},
    "source_market": {"fr": "Yahoo Finance", "en": "Yahoo Finance"},
    "source_sample": {"fr": "Échantillon fictif", "en": "Invented sample"},
    # Chart
    "axis_base_100": {"fr": "Indice, base 100 au départ", "en": "Index, start = 100"},
    "axis_performance": {
        "fr": "Performance depuis le départ (%)",
        "en": "Performance since the start (%)",
    },
    "axis_gap": {
        "fr": "Écart avec le CAC 40 (points de %)",
        "en": "Gap with the CAC 40 (percentage points)",
    },
    # Indicators
    "indicators": {"fr": "Indicateurs détaillés", "en": "Detailed indicators"},
    "performance": {"fr": "Performance", "en": "Performance"},
    "gap": {"fr": "Écart avec le CAC 40", "en": "Gap with the CAC 40"},
    "volatility": {"fr": "Volatilité annualisée", "en": "Annualised volatility"},
    "max_drawdown": {"fr": "Baisse maximale", "en": "Maximum drawdown"},
    "best_day": {"fr": "Meilleure séance", "en": "Best day"},
    "worst_day": {"fr": "Pire séance", "en": "Worst day"},
    "benchmark": {"fr": "Indice de référence", "en": "Benchmark"},
    # Answer to the financial question
    "both_above": {
        "fr": "Les deux banques font mieux que l'indice : cela suggère un effet de secteur.",
        "en": "Both banks beat the index: this suggests a sector effect.",
    },
    "both_below": {
        "fr": "Les deux banques font moins bien que l'indice : cela suggère un effet de secteur.",
        "en": "Both banks lag the index: this suggests a sector effect.",
    },
    "mixed": {
        "fr": "Les deux banques évoluent différemment : l'effet semble propre à chacune.",
        "en": "The two banks behave differently: the effect looks specific to each bank.",
    },
    "both_close": {
        "fr": "Les deux banques sont proches de l'indice : aucun effet net sur cette période.",
        "en": "Both banks are close to the index: no clear effect over this period.",
    },
    # Status of the data
    "status_LIVE": {
        "fr": "Cours réels téléchargés de Yahoo Finance le {date}",
        "en": "Real prices downloaded from Yahoo Finance on {date}",
    },
    "status_CACHE": {
        "fr": "Cours réels enregistrés : téléchargés de Yahoo Finance le {date}",
        "en": "Saved real prices: downloaded from Yahoo Finance on {date}",
    },
    "status_SAMPLE": {
        "fr": "Prix FICTIFS créés pour les tests : ce ne sont pas des données de marché",
        "en": "INVENTED prices created for tests: this is not market data",
    },
    "status_UNAVAILABLE": {
        "fr": "Données indisponibles. Cliquez sur Actualiser, ou choisissez l'échantillon fictif.",
        "en": "Data unavailable. Click Refresh, or choose the invented sample.",
    },
    "problem": {
        "fr": "Yahoo Finance n'a pas répondu : voici la dernière copie enregistrée.",
        "en": "Yahoo Finance did not answer: this is the last saved copy.",
    },
    "quality": {
        "fr": "{start} au {end} : {common} dates communes. "
        "Dates incomplètes retirées : {removed}. "
        "Cours de clôture quotidiens, hors dividendes. Actions en euros, indice en points.",
        "en": "{start} to {end}: {common} common dates. "
        "Incomplete dates removed: {removed}. "
        "Daily closing prices, dividends excluded. Shares in euros, index in points.",
    },
    # Page controls added in version 1.1
    "theme": {"fr": "Thème", "en": "Theme"},
    "theme_light": {"fr": "Clair", "en": "Light"},
    "theme_dark": {"fr": "Sombre", "en": "Dark"},
    "export": {"fr": "Télécharger le CSV", "en": "Download CSV"},
    # More indicators
    "sharpe": {"fr": "Ratio de Sharpe", "en": "Sharpe ratio"},
    "beta": {"fr": "Bêta avec le CAC 40", "en": "Beta with the CAC 40"},
    "correlation": {"fr": "Corrélation avec le CAC 40", "en": "Correlation with the CAC 40"},
    # Titles of the sections
    "question": {
        "fr": "Les deux banques ont-elles fait mieux que le CAC 40 ?",
        "en": "Did the two banks do better than the CAC 40?",
    },
    "verdict_detail": {
        "fr": "Sur la période choisie : BNP Paribas {bnp}, Société Générale {gle} "
        "par rapport à l'indice.",
        "en": "Over the chosen period: BNP Paribas {bnp}, Société Générale {gle} "
        "compared with the index.",
    },
    "section_comparison": {"fr": "Comparaison des trois séries", "en": "The three series compared"},
    "section_periods": {
        "fr": "La conclusion dépend-elle de la période ?",
        "en": "Does the conclusion depend on the period?",
    },
    "section_risk_return": {"fr": "Performance et risque", "en": "Performance and risk"},
    "section_drawdown": {
        "fr": "Baisse depuis le dernier sommet",
        "en": "Fall from the last peak",
    },
    "section_correlation": {
        "fr": "Les séries bougent-elles ensemble ?",
        "en": "Do the series move together?",
    },
    "section_monthly": {"fr": "Performance de chaque mois", "en": "Performance of each month"},
    # How to read each chart
    "help_risk_return": {
        "fr": "En haut : plus de gain. À droite : plus de risque.",
        "en": "Higher: more gain. Further right: more risk.",
    },
    "help_drawdown": {
        "fr": "0 % : le cours est à son plus haut. -20 % : il a perdu un cinquième depuis.",
        "en": "0%: the price is at its highest. -20%: it has lost one fifth since then.",
    },
    "help_correlation": {
        "fr": "1 : toujours dans le même sens. 0 : aucun lien.",
        "en": "1: always in the same direction. 0: no link.",
    },
    "help_monthly": {
        "fr": "Le premier et le dernier mois peuvent être incomplets.",
        "en": "The first and last months can be incomplete.",
    },
    "axis_drawdown": {"fr": "Écart avec le sommet (%)", "en": "Distance to the peak (%)"},
    "axis_risk": {"fr": "Volatilité annualisée (%)", "en": "Annualised volatility (%)"},
    "axis_monthly": {"fr": "Performance du mois (%)", "en": "Performance of the month (%)"},
    # Conclusion by period
    "column_period": {"fr": "Période", "en": "Period"},
    "column_reading": {"fr": "Lecture", "en": "Reading"},
    "short_both_above": {
        "fr": "Effet de secteur possible (au-dessus)",
        "en": "Possible sector effect (above)",
    },
    "short_both_below": {
        "fr": "Effet de secteur possible (en dessous)",
        "en": "Possible sector effect (below)",
    },
    "short_mixed": {"fr": "Effet propre à chaque banque", "en": "Effect specific to each bank"},
    "short_both_close": {"fr": "Proches de l'indice", "en": "Close to the index"},
    "note_neutral": {
        "fr": "Avec un écart de moins de {zone} point, la banque est dite proche de l'indice.",
        "en": "With a gap of less than {zone} point, a bank is considered close to the index.",
    },
    "banks_together": {
        "fr": "Les deux banques sont plus liées entre elles ({value}) qu'avec l'indice : "
        "elles partagent un mouvement de secteur.",
        "en": "The two banks are more linked to each other ({value}) than to the index: "
        "they share a sector movement.",
    },
    "banks_apart": {
        "fr": "Les deux banques ne sont pas plus liées entre elles ({value}) qu'avec l'indice.",
        "en": "The two banks are not more linked to each other ({value}) than to the index.",
    },
    "conclusion_stable": {
        "fr": "La lecture est la même sur les quatre périodes : la conclusion est stable.",
        "en": "The reading is the same for the four periods: the conclusion is stable.",
    },
    "conclusion_changes": {
        "fr": "La lecture change selon la période : la conclusion doit rester prudente.",
        "en": "The reading changes with the period: the conclusion must remain careful.",
    },
    "note_sharpe": {
        "fr": "Ratio de Sharpe : taux sans risque de {rate}. "
        "Il n'est pas affiché sur une période trop courte.",
        "en": "Sharpe ratio: risk-free rate of {rate}. "
        "It is not shown when the period is too short.",
    },
    "disclaimer": {
        "fr": "Projet étudiant ESILV. Les performances passées ne prédisent pas l'avenir. "
        "Ceci n'est pas un conseil en investissement.",
        "en": "ESILV student project. Past performance does not predict the future. "
        "This is not investment advice.",
    },
}


def t(key: str, lang: str) -> str:
    """Return the text for this key in the chosen language."""
    return TEXTS[key][lang]
