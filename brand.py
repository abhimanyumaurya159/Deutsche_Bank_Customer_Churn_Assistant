"""
brand.py
========
ONE place for the app's name, colours and disclaimer. The dashboard (app.py), the login page
(auth_gate.py) and the AI assistant (ai_assistant.py) all read from here, so a rebrand is a one-file change.

This is an UNOFFICIAL portfolio demo. The data is synthetic (generate_bank_data.py) and is not
Deutsche Bank's data. Keep DISCLAIMER visible whenever the app or its screenshots are shared.
"""

APP_NAME = "Deutsche Bank Customer Churn Assistant"   # browser tab, login page and page heading
BANK_NAME = "Deutsche Bank"                # full bank name used in text and by the AI
BANK_SHORT = "DEUTSCHE"                    # short name for the navigation bar (shown as "DEUTSCHE BANK")
AI_NAME = "Deutsche Bank Churn Assistant"  # name of the chat assistant

DISCLAIMER_SHORT = "Unofficial demo · synthetic data"
DISCLAIMER = ("Unofficial portfolio demo, not affiliated with or endorsed by Deutsche Bank AG. "
              "All customers, accounts, complaints and figures are synthetic.")

# Brand chrome colours (navigation bar, borders, buttons): Deutsche Bank-inspired blue & white theme.
# No logo: the nav badge is a plain circle, so the app is never mistaken for the bank's own site.
PRIMARY = "#0018A8"                 # Deutsche Bank blue
PRIMARY_DARK = "#00106B"            # deep blue (navigation gradient)
ACCENT = "#5BA4FF"                  # sky blue highlight
