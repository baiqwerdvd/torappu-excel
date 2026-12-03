from .medal_const_data import MedalConstData
from .medal_group_type_data import MedalGroupTypeData
from .medal_link_data import MedalLinkData
from .medal_per_data import MedalPerData
from .medal_type_data import MedalTypeData
from ..common import BaseStruct


class MedalData(BaseStruct):
    medalList: list[MedalPerData]
    medalTypeData: dict[str, MedalTypeData]
    medalLinkData: dict[str, MedalLinkData]
    medalGroupTypeData: dict[str, MedalGroupTypeData]
    constData: MedalConstData
