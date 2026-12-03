from ..common import BaseStruct


class MedalLinkData(BaseStruct):
    linkId: str
    medalIds: list[str]
