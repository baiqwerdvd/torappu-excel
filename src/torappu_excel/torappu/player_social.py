from msgspec import field

from .player_friend_assist import PlayerFriendAssist
from .player_medal_board import PlayerMedalBoard
from .player_social_reward import PlayerSocialReward
from ..common import BaseStruct


class PlayerSocial(BaseStruct):
    yCrisisSs: str
    yCrisisV2Ss: str
    assistCharList: list[PlayerFriendAssist | None]
    yesterdayReward: PlayerSocialReward
    medalBoard: PlayerMedalBoard | None = field(default=None)
    medalBoardList: list[PlayerMedalBoard] | None = field(default=None)
    starFriendFlag: int | None = None
