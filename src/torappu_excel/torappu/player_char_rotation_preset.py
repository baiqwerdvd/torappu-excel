from .player_char_rotation_slot import PlayerCharRotationSlot
from ..common import BaseStruct


class PlayerCharRotationPreset(BaseStruct):
    name: str
    background: str
    homeTheme: str
    slots: list[PlayerCharRotationSlot]
    profile: str | None = None
    profileInst: int | None = None
    profileSp: bool | None = None
