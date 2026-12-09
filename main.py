"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Stdlib only, no network, no secrets, no reads outside this repo.
The playbook text is embedded below as a constant.
"""

import os

PLAYBOOK = """72H $500 PLAYBOOK: 2x$250 LANDING PAGES
H0-8: On Google Maps list 30 local plumbers/salons with no website or a broken one. Buyer: owner losing calls to rivals with a booking page. Deliverable: 1-page site + click-to-call + booking form, built with AI in ~3h. Price: $250 each; $125 upfront via Stripe link, $125 on delivery.
SCRIPT (email): "Hi [Name], I found [Business] on Maps with no booking page, so callers go to [Competitor]. I made you a 1-page demo: [link]. $250 total, $125 to start, live in 24h. Reply YES and I finish it today - [Your Name]."
H8-24: Build 1 demo per niche with AI from Google reviews; email all 30 owners the script above.
H24-36: No reply? Send once: "Hi [Name], quick follow-up - your demo is still live at [link]. I can finish it today for $125 to start. Shall I? - [Your Name]." Close 2 buyers, collect $250 upfront.
H36-72: Finish both sites, send live links, test a booking end to end, collect $250 balance. Total $250+$250=$500."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
