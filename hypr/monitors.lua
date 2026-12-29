-- always configure the laptop display
hl.monitor({
    output = "eDP-1",
    mode = "1920x1080@60",
    position = "auto",
    scale = 1.2,
})

hl.monitor({
    output = "HDMI-A-1",
    mode = "1920x1080@180",
    position = "auto",
    scale = 1, vrr = 1
})

hl.config({
    misc = {
        vrr = 1,
    },
})

-- per-monitor workspaces
for i = 1, 5 do
    hl.workspace_rule({
        workspace = "name:HDMI-A-1:" .. i,
        monitor = "HDMI-A-1",
        default = (i == 1),
    })
end

-- register workspace rules for the internal display
for i = 1, 5 do
    hl.workspace_rule({
        workspace = "name:eDP-1:" .. i,
        monitor = "eDP-1",
        default = (i == 1),
    })
end

