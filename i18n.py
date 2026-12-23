"""
User-facing strings on the Python side (menu bar, preferences, history,
fix labels), in English and French. The popup (panel.html) has its own copy
of the same wording; both follow UI_LANGUAGE from config.py ("en" by default).
"""

try:
    from config import UI_LANGUAGE
except ImportError:
    UI_LANGUAGE = "en"

LANGUAGES = {"en": "English", "fr": "Français"}  # each shown in its own language
LANG = UI_LANGUAGE if UI_LANGUAGE in LANGUAGES else "en"

STRINGS = {
    "en": {
        "mode_casual": "Correction",
        "mode_pro": "Pro",
        "mode_custom": "Custom",
        "kind_accent": "Accent",
        "kind_case": "Capitalization",
        "kind_punctuation": "Punctuation",
        "kind_spelling": "Spelling",
        "kind_agreement": "Agreement",
        "kind_conjugation": "Conjugation",
        "kind_grammar": "Grammar",
        "kind_rewrite": "Rewrite",
        "menu_prefs": "Preferences…",
        "menu_history": "History",
        "menu_empty": "No corrections yet",
        "menu_quit": "Quit TextPolish",
        "menu_language": "Language",
        "menu_login": "Open at Login",
        "history_tip": "Click to copy the corrected text",
        "prefs_title": "Preferences",
        "prefs_label": "Keyboard shortcut (pynput format, e.g. <cmd>+<alt>+g):",
        "cancel": "Cancel",
        "save": "Save",
        "ax_title": "Accessibility permission required",
        "ax_text": "TextPolish needs Accessibility access to listen for the global "
                   "keyboard shortcut. Grant it in System Settings → Privacy & "
                   "Security → Accessibility, then restart TextPolish.",
        "ax_open": "Open System Settings",
        # Errors shown in the popup, the setup window and the preferences
        "err_too_long": "Text too long ({count} characters, max {max}). Select a shorter passage.",
        "err_connection": "Cannot connect to Ollama. Make sure it is running: `ollama serve`",
        "err_timeout": "Ollama request timed out after {seconds}s. Try a shorter text or "
                       "increase OLLAMA_TIMEOUT in config.py.",
        "err_model_missing": "Model '{model}' not found. Install it with: `ollama pull {model}`",
        "err_ollama": "Ollama returned an error: {detail}",
        "err_unreadable": "Ollama sent an unreadable response. Try again.",
        "err_dropped": "Lost the connection to Ollama while it was answering. Try again.",
        "err_truncated": "The model ran out of context and the result is incomplete. "
                         "Select a shorter passage.",
        "err_empty": "The model returned an empty response. Try again.",
        "err_disk": "Not enough disk space: {needed:.1f} GB free needed, {free:.1f} GB available.",
        "err_pull_stopped": "The download stopped (network?). Try again: it resumes where it stopped.",
        "err_pull_ended": "The download ended before it finished. Try again.",
        "err_key": "Unrecognised key: '{key}'",
        "err_no_key": "No main key found in shortcut: '{shortcut}'",
        # Windows panel (experimental)
        "no_selection": "No text selected — select text first",
        "status_prepare": "Preparing correction",
        "status_load": "Loading local model",
        "status_rewrite": "Rewriting text",
        "status_finish": "Finishing",
        "custom_title": "Custom instruction",
        "custom_label": "Describe how to rewrite the text:",
        "custom_default": "Rewrite this text keeping my style, make it punchier.",
        "apply": "Apply",
    },
    "fr": {
        "mode_casual": "Correction",
        "mode_pro": "Pro",
        "mode_custom": "Sur mesure",
        "kind_accent": "Accent",
        "kind_case": "Majuscule",
        "kind_punctuation": "Ponctuation",
        "kind_spelling": "Orthographe",
        "kind_agreement": "Accord",
        "kind_conjugation": "Conjugaison",
        "kind_grammar": "Grammaire",
        "kind_rewrite": "Reformulation",
        "menu_prefs": "Préférences…",
        "menu_history": "Historique",
        "menu_empty": "Aucune correction pour l'instant",
        "menu_quit": "Quitter TextPolish",
        "menu_language": "Langue",
        "menu_login": "Ouvrir au démarrage",
        "history_tip": "Cliquer pour copier le texte corrigé",
        "prefs_title": "Préférences",
        "prefs_label": "Raccourci clavier (format pynput, ex. <cmd>+<alt>+g) :",
        "cancel": "Annuler",
        "save": "Enregistrer",
        "ax_title": "Autorisation d'accessibilité requise",
        "ax_text": "TextPolish a besoin de l'accès Accessibilité pour détecter le "
                   "raccourci clavier global. Autorisez-le dans Réglages Système → "
                   "Confidentialité et sécurité → Accessibilité, puis relancez TextPolish.",
        "ax_open": "Ouvrir Réglages Système",
        # Errors shown in the popup, the setup window and the preferences
        "err_too_long": "Texte trop long ({count} caractères, {max} au maximum). Sélectionne un passage plus court.",
        "err_connection": "Connexion à Ollama impossible. Vérifie qu'il est lancé : `ollama serve`",
        "err_timeout": "Ollama n'a pas répondu après {seconds} s. Essaie un texte plus court ou "
                       "augmente OLLAMA_TIMEOUT dans config.py.",
        "err_model_missing": "Modèle « {model} » introuvable. Installe-le avec : `ollama pull {model}`",
        "err_ollama": "Ollama a renvoyé une erreur : {detail}",
        "err_unreadable": "Ollama a envoyé une réponse illisible. Réessaie.",
        "err_dropped": "La connexion à Ollama a été coupée pendant la réponse. Réessaie.",
        "err_truncated": "Le modèle a manqué de place et le résultat est incomplet. "
                         "Sélectionne un passage plus court.",
        "err_empty": "Le modèle a renvoyé une réponse vide. Réessaie.",
        "err_disk": "Espace disque insuffisant : il faut {needed:.1f} Go libres, {free:.1f} Go disponibles.",
        "err_pull_stopped": "Le téléchargement s'est arrêté (réseau ?). Réessaie : il reprend où il en était.",
        "err_pull_ended": "Le téléchargement s'est arrêté avant la fin. Réessaie.",
        "err_key": "Touche non reconnue : « {key} »",
        "err_no_key": "Il manque la touche principale dans le raccourci : « {shortcut} »",
        # Windows panel (experimental)
        "no_selection": "Aucun texte sélectionné — sélectionnez d'abord du texte",
        "status_prepare": "Préparation de la correction",
        "status_load": "Chargement du modèle local",
        "status_rewrite": "Réécriture du texte",
        "status_finish": "Finalisation",
        "custom_title": "Instruction sur mesure",
        "custom_label": "Décrivez comment réécrire le texte :",
        "custom_default": "Réécris ce texte en gardant mon style, rends-le plus percutant.",
        "apply": "Appliquer",
    },
}


def t(key: str, lang: str | None = None) -> str:
    return STRINGS[lang or LANG][key]


def set_language(lang: str) -> None:
    """Switch the interface language for the running app (menu → Language)."""
    global LANG
    if lang in LANGUAGES:
        LANG = lang
