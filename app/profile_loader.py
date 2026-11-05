import json
import os
from pathlib import Path

def load_candidate_profile():
    profile_path = os.getenv("CANDIDATE_PROFILE_PATH")

    if not profile_path:
        raise RuntimeError(
            "CANDIDATE_PROFILE_PATH n'est pas configuré"
        )

    path = Path(profile_path)

    if not path.is_file():
        raise FileNotFoundError(
            "Profil candidat introuvable"
        )

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)
