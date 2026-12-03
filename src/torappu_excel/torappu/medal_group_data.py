from .medal_expire_time import MedalExpireTime
from .medal_group_type import MedalGroupType
from ..common import BaseStruct


class MedalGroupData(BaseStruct):
    groupId: str
    groupName: str
    groupDesc: str
    groupType: MedalGroupType
    medalId: list[str]
    sortId: int
    groupBackColor: str
    groupGetTime: int
    sharedExpireTimes: list[MedalExpireTime] | None
    linkedActIds: list[str] | None
