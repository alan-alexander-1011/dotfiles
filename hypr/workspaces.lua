-- laptop

for i = 1, 5 do

    hl.bind(
        MOD .. " + ALT + " .. i,
        hl.dsp.focus({
            workspace = "name:eDP-1:" .. i
        })
    )


    hl.bind(
        MOD .. " + SHIFT + ALT + " .. i,
        hl.dsp.window.move({
            workspace = "name:eDP-1:" .. i
        })
    )

end



-- hdmi

for i = 1, 5 do

    hl.bind(
        MOD .. " + " .. i,
        hl.dsp.focus({
            workspace = "name:HDMI-A-1:" .. i
        })
    )


    hl.bind(
        MOD .. " + SHIFT + " .. i,
        hl.dsp.window.move({
            workspace = "name:HDMI-A-1:" .. i
        })
    )

end

hl.bind("SUPER + S", hl.dsp.workspace.toggle_special("scratchpad"))

-- ws rules
hl.on("workspace.created", function(ws)
    if ws.name == "special:scratchpad" and ws.is_empty then
        hl.exec_cmd("kitty --class scratchpad")
    end
end)
