"""Reasoning-layer errors.

These are DOMAIN exceptions: they carry no HTTP knowledge. The HTTP boundary
(main.py) is responsible for mapping them to status codes.
"""


class ProviderUnavailableError(RuntimeError):
    """The reasoning provider (LLM) could not be reached or failed to respond.

    RECOVERABLE by design: a provider hiccup (503/429/timeout/transport error)
    is not a bug in the request. The core degrades gracefully on this — it routes
    the residue to human review and finishes the run `done` + `partial` (ADR-0006)
    — so main.py maps this to a 503, never an unhandled 500.
    """
