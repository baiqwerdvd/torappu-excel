from ..common import CustomIntEnum


class MedalGroupType(CustomIntEnum):
    NONE = "NONE", 0
    ALL = "ALL", 1
    PERIOD_GROUP = "PERIOD_GROUP", 2
    EPISODES_GROUP = "EPISODES_GROUP", 3
    LONG_TERM_GROUP = "LONG_TERM_GROUP", 4
    ACTIVITY_GROUP = "ACTIVITY_GROUP", 5
