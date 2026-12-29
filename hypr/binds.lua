-- mouse

hl.bind(
    MOD .. " + mouse:272",
    hl.dsp.window.drag(),
    { mouse = true }
)


hl.bind(
    MOD .. " + mouse:273",
    hl.dsp.window.resize(),
    { mouse = true }
)



-- terminal

hl.bind(
    MOD .. " + Return",
    hl.dsp.exec_cmd("env -u GLFW_IM_MODULE kitty")
)



-- kill

hl.bind(
    MOD .. " + SHIFT + Q",
    hl.dsp.window.close()
)



-- launchers

hl.bind(
    MOD .. " + R",
    hl.dsp.exec_cmd("fuzzel --list-executables-in-path")
)


hl.bind(
    MOD .. " + grave",
    hl.dsp.exec_cmd("fuzzel")
)



-- focus

hl.bind(MOD .. " + left",
    hl.dsp.focus({ direction = "left" })
)

hl.bind(MOD .. " + down",
    hl.dsp.focus({ direction = "down" })
)

hl.bind(MOD .. " + up",
    hl.dsp.focus({ direction = "up" })
)

hl.bind(MOD .. " + right",
    hl.dsp.focus({ direction = "right" })
)



-- move windows

hl.bind(MOD .. " + SHIFT + left",
    hl.dsp.window.move({ direction = "left" })
)

hl.bind(MOD .. " + SHIFT + down",
    hl.dsp.window.move({ direction = "down" })
)

hl.bind(MOD .. " + SHIFT + up",
    hl.dsp.window.move({ direction = "up" })
)

hl.bind(MOD .. " + SHIFT + right",
    hl.dsp.window.move({ direction = "right" })
)



-- maximize windows

hl.bind("SUPER + SHIFT + F", hl.dsp.window.fullscreen({
    mode = "maximized",
    action = "toggle"
}))



-- layout

hl.bind(
    MOD .. " + F",
    hl.dsp.window.fullscreen()
)


hl.bind(
    MOD .. " + SHIFT + Space",
    hl.dsp.window.float({ action = "toggle" })
)


hl.bind(
    MOD .. " + Space",
    hl.dsp.window.cycle_next()
)



-- screenshot
hl.bind("Print", hl.dsp.exec_cmd('pkill -x slurp && exit 0; region=$(slurp) && [ -n "$region" ] && mkdir -p /tmp/screenshots && grim -g "$region" -t ppm - | tee "/tmp/screenshots/$(date +%Y%m%d_%H%M%S).ppm" | satty --floating-hack --filename -'))
hl.bind("SHIFT + Print", hl.dsp.exec_cmd('selected=$(find /tmp/screenshots -maxdepth 1 -type f -name \'*.ppm\' -printf \'%f\n\' | sort -r | fuzzel --dmenu --with-nth=1 --prompt=\'screenshots: \') && satty --floating-hack --filename "/tmp/screenshots/$selected"'))



--clipboard
hl.bind( MOD .. " + V",
    hl.dsp.exec_cmd(
        "sh -c 'cliphist list | fuzzel --dmenu | cliphist decode | wl-copy'"
    )
)



-- lock
hl.bind( MOD .. " + L", hl.dsp.exec_cmd("hyprlock"))



-- exit

hl.bind(
    MOD .. " + SHIFT + E",
    hl.dsp.exit()
)
