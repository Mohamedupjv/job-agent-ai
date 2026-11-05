
import json
import os


def load_candidate_profile():
    raw_profile = os.getenv("CANDIDATE_PROFILE_JSON")

    if not raw_profile:
        raise RuntimeError(
            "CANDIDATE_PROFILE_JSON n'est pas configuré"
        )

    try:
        profile = json.loads(raw_profile)
    except json.JSONDecodeError as exc:
        raise RuntimeError(
            "Le profil candidat contient un JSON invalide"
        ) from exc

    if not isinstance(profile, dict):
        raise RuntimeError(
            "Le profil candidat doit être un objet JSON"
        )

    return profile
