-- Enable blur for Waybar
hl.layer_rule({ match = { namespace = "fabric" }, blur = true, ignore_alpha = 0.35, no_anim = true })
hl.layer_rule({ match = { namespace = "^(kitty)$" }, blur = true,})

-- make kitty float
hl.window_rule({
    match = { class = "scratchpad" },
    float = true,
    size = { "monitor_w * 0.7", "monitor_h * 0.8" },
    move = { "monitor_w * 0.15", "monitor_h * 0.1" },
})

