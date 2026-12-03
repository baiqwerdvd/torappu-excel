from msgspec import field

from .player_activity import PlayerActivity
from .player_good_item_data import PlayerGoodItemData
from .player_good_progress_data import PlayerGoodProgressData
from .player_template_shop import PlayerTemplateShop
from .voice_lang_type import VoiceLangType
from ..common import BaseStruct


class PlayerAutoChessPerm(BaseStruct):
    band: dict[str, int]
    trainingModeFin: dict[str, int]
    globalBan: bool | None = field(default=None)
    latestVersion: str | None = field(default=None)
    seasons: dict[str, "PlayerAutoChessPerm.SeasonData"] | None = field(default=None)
    shop: "PlayerAutoChessPerm.ShopData | None" = field(default=None)
    skinSelect: str | None = field(default=None)
    skins: dict[str, "PlayerAutoChessPerm.SkinInfo"] | None = field(default=None)

    class SeasonData(BaseStruct):
        versionId: str
        mode: dict[str, "PlayerAutoChessPerm.SeasonData.Mode"]
        band: dict[str, "PlayerAutoChessPerm.SeasonData.BandElem"]
        chessSquad: dict[str, PlayerActivity.PlayerActAutoChessActivity.AutoChessSquadSlot]
        protectTs: int
        trophyNum: int
        farmCoin: int
        missionPoint: "PlayerAutoChessPerm.SeasonData.MissionPoint"
        scene: PlayerActivity.PlayerActAutoChessActivity.Scene
        team: PlayerActivity.PlayerActAutoChessActivity.Team
        soldOut: bool
        match: PlayerActivity.PlayerActAutoChessActivity.MatchInfo | None = field(default=None)

        class Mode(BaseStruct):
            unlock: bool
            open: bool
            completeCnt: int

        class BandElem(BaseStruct):
            bandId: str
            forceOpen: bool
            progress: PlayerActivity.PlayerActAutoChessActivity.BandUnlockProgress
            passCnt: int

        class MissionPoint(BaseStruct):
            point: int
            recv: list[str]

    class ShopData(BaseStruct):
        permShop: PlayerTemplateShop
        seasonShop: dict[str, "PlayerAutoChessPerm.ShopData.SeasonShop"]

        class SeasonShop(BaseStruct):
            coin: int
            coinUsed: int
            info: list[PlayerGoodItemData]
            progressInfo: dict[str, PlayerGoodProgressData]
            mainRewardRecv: list[str]

    class SkinInfo(BaseStruct):
        unlockTs: int
        voiceLan: VoiceLangType
