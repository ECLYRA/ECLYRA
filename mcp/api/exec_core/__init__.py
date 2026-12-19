"""exec_core: the shared executive-security core of Eclyra (Community and Pro).

Pure Python standard library, no I/O, no import outside this package. The package is shipped byte-identically in
both editions; ``MANIFEST`` lists the SHA-256 of every module and the parity test of each edition recomputes it.
Licence: the licence of the repository that ships it (no per-file header, so the files stay byte-identical).

Modules: ``identity`` (finding identity, weakness class, asset key), ``stats`` (the one stats function),
``score`` (Cyber Score v1), ``project`` (project reference score), ``legend`` (shared vocabulary), ``actions``
(Prioritized Treatment Plan: actions, status machine, history), ``retest`` (retest verdicts with this identity),
``framework_catalogues`` + ``frameworks_assess`` (framework technical assessment: 4 states per control, applicability
from declared facts only), ``profile`` (application profile: validation, provenance, view), ``report_model`` (the one
report document, schema eclyra-report/v2) + ``report_markdown`` (its Markdown rendering), ``executive`` (the one
executive block of a campaign / project), ``static_text`` (Eclyra's own published texts, kept out of the secret
redaction), ``maintenance`` (maintenance windows: the owner's launch policy and its evaluation; reads the host's
time-zone database through ``zoneinfo``; launch-target matching through ``ipaddress``), ``taxonomy`` (security event
names and fields, secret and control-character hygiene of log values, failed-login minimisation).

1.5.0 (cross-reviews of the executive V2): one treatment action per (asset, weakness class) with the migration of the
per-fix-item ids, retest coverage gate, risk acceptance with a named owner and an expiry, launch restrictions and a
digest of the coverage signals in the score gate, what holds the rating (next cap level, top classes), framework lines
gated by the declared applicability, test references without ISO 27001, proof attributed to the testing agent.

1.5.1: launch-target matching recognises host names without a dot (container names, ``localhost``, intranet short
names); a bare label still never acts as a parent domain.

1.5.2: the maintenance decision recorded at launch is shown in words (``maintenance.launch_view``): an administrator
override (account, time, reason) in the executive document and in the report's method and coverage facts.
"""

VERSION = "1.5.2"

MANIFEST = {
    "actions.py": "d22bd52f407d85a2a76de89ae6af9fb45f85aad2e1e9bef6013e1189b2cc7c61",
    "executive.py": "84806f4a31f9cf89efbe65c3b71cac9965844422f268d025e23638bcf9fa5fbd",
    "framework_catalogues.py": "50b7f630da0b810939306d5fac82907959f2723d96906aec9a5a672e4c6810d6",
    "frameworks_assess.py": "bd8e4577eba77a273c1d284d5a6b420405c7d2938592e63251ec7a85045f0536",
    "identity.py": "a76e274fd1079c53b683543f98ef411b89f288f518cb38c4e59a787ada7f326f",
    "legend.py": "779a5adbbd0cb5527128610c08912e605acce320e9d75f58a1e1184e423cb3c0",
    "maintenance.py": "e544b339af5373782c046163eb284e11b5d965f3de2aaf3fac9563f20fd823f4",
    "profile.py": "24af58e257cecf79113f19285cfb9ae3586c05497b0c68d904da8690398e3997",
    "project.py": "c9055d2f6a7e66ef61617c237c81006063efb9df5da656256f006f87b7c1b9a7",
    "report_markdown.py": "6699d3ba2ce94d8daad23e81d15a64dc233dff861bee8f03226f39e889a84642",
    "report_model.py": "b9c636a69ae090116b775d978a2f8a3dd8446d40b1540ea62c6232bf3f234a22",
    "retest.py": "392dace457e9168d7bbec9b6189e17e115053d323ad1e5bb03bb619bce4eb419",
    "score.py": "9f3e5dd5f5bff923732bf308f3e7c41eb6e47957682b7cbfc60851b3b5e3facf",
    "static_text.py": "78329b044eeb81cf197ba7bc44577bc46a4c73456a61b138f82c31f29e340c4c",
    "stats.py": "a910309806534e1f426c26cf95fb289828a78cda8e7f44bce484cd2bd6860489",
    "taxonomy.py": "e45c1a695398055a901b16ce39fe98f9c32ac1f0814bca59fa99cbe3c8f710f4",
}
