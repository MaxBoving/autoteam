from dataclasses import dataclass, asdict

@dataclass
class TeamState:
    user_prompt: str
    plan: str = ""
    git_diff: str = ""
    review_feedback: str = ""

    def as_dict(self):
        return asdict(self)
