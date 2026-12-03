"""Content-addressed cache. A key is a hash of everything that could change the result.

Change the prompt, the model, the case or the check text and you get a new key, so only
the work that changed gets rerun. Commit cache/ and anyone can replay your runs with no API key.
"""

import hashlib
import json
import os
from pathlib import Path

CACHE_DIR = Path(__file__).resolve().parent.parent / "cache"


class CacheMiss(RuntimeError):
    pass


def key(*parts):
    blob = json.dumps(parts, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


PROVIDER_KEYS = {"anthropic": "ANTHROPIC_API_KEY", "openai": "OPENAI_API_KEY", "openrouter": "OPENROUTER_API_KEY"}


def has_key(model):
    """True if the key this model's provider needs is set. A key for some other provider doesn't count:
    an attendee with OPENAI_API_KEY exported can't call anthropic/claude-*.
    Other providers aren't checked: the call is tried and reports its own error."""
    env_var = PROVIDER_KEYS.get(model.split("/", 1)[0])
    return bool(os.getenv(env_var)) if env_var else True


def offline(model=None):
    """Offline when EVALS_OFFLINE=1, or when the key for `model`'s provider isn't set.
    Without a model, offline unless at least one of the configured models and judge has its key."""
    if os.getenv("EVALS_OFFLINE") == "1":
        return True
    if model is None:
        from evals.core import DEFAULT_JUDGE, DEFAULT_MODELS
        return not any(has_key(m) for m in [*DEFAULT_MODELS, DEFAULT_JUDGE])
    return not has_key(model)


def cached(kind, k, compute, model=None):
    path = CACHE_DIR / kind / f"{k}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    if offline(model):
        who = f" for {model}" if model else ""
        raise CacheMiss(f"No cached {kind} for key {k}, and no API key is set{who} "
                        "(see the Setup section of README.md).")
    value = compute()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=1, ensure_ascii=False), encoding="utf-8")
    return value
