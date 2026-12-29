-- restartable services
local function restart_services()
    -- hyprpaper 
    hl.exec_cmd("pkill -x hyprpaper; hyprpaper")

    -- fabric 
    hl.exec_cmd(
        "pkill -f '/home/alexander/.config/fabric/venv/bin/python3 /home/alexander/.config/fabric/main.py'; /home/alexander/.config/fabric/venv/bin/python3 /home/alexander/.config/fabric/main.py"
    )

    hl.exec_cmd("/home/alexander/.config/fabric/venv/bin/python3 /home/alexander/.config/fabric/main.py")
end

-- one-time startup
hl.on("hyprland.start", function()
    hl.exec_cmd("dbus-update-activation-environment --systemd --all")

    -- clipboard
    hl.exec_cmd("wl-paste --type text --watch cliphist store")
    hl.exec_cmd("wl-paste --type image --watch cliphist store")

    -- system
    hl.exec_cmd("nm-applet")
    hl.exec_cmd("fcitx5 -d")

    -- hyprpaper 
    hl.exec_cmd("hyprpaper")

    -- fabric 
    hl.exec_cmd("/home/alexander/.config/fabric/venv/bin/python3 /home/alexander/.config/fabric/main.py")
end)


-- ctrl + alt + super + r
hl.bind("CTRL + ALT + SUPER + R", restart_services)
