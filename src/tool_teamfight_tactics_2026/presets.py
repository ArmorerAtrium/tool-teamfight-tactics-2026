"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Odds Calculator': 'Odds Calculator for Teamfight Tactics.',
    'Unit Builder': 'Preset Unit Builder on the Teamfight Tactics page.',
    'Item Builder': 'Teamfight Tactics entry called Item Builder.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# kzkn-f376
