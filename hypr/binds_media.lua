hl.bind(
    "XF86AudioRaiseVolume",
    hl.dsp.exec_cmd(
        "pactl set-sink-volume @DEFAULT_SINK@ +10%"
    )
)


hl.bind(
    "XF86AudioLowerVolume",
    hl.dsp.exec_cmd(
        "pactl set-sink-volume @DEFAULT_SINK@ -10%"
    )
)


hl.bind(
    "XF86AudioMute",
    hl.dsp.exec_cmd(
        "pactl set-sink-mute @DEFAULT_SINK@ toggle"
    )
)


hl.bind(
    "XF86AudioMicMute",
    hl.dsp.exec_cmd(
        "pactl set-source-mute @DEFAULT_SOURCE@ toggle"
    )
)
