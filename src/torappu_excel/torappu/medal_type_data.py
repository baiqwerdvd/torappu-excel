from .medal_group_data import MedalGroupData
from .medal_sub_type_data import MedalSubTypeData
from ..common import BaseStruct


class MedalTypeData(BaseStruct):
    medalGroupId: str
    sortId: int
    medalName: str
    subTypeDatas: list[MedalSubTypeData]
    groupData: list[MedalGroupData]
