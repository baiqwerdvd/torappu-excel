from .medal_group_type import MedalGroupType
from ..common import BaseStruct


class MedalGroupTypeData(BaseStruct):
    groupType: MedalGroupType
    groupTypeName: str
    sortId: int
