from typing import Any, Iterable

import fabric
from fabric.widgets.box import Box
from fabric.widgets.centerbox import CenterBox
from fabric.widgets.button import Button
from fabric.widgets.label import Label
from fabric.widgets.scale import Scale
from fabric.widgets.widget import Widget
from fabric.widgets.circularprogressbar import CircularProgressBar
from fabric.widgets.revealer import Revealer
#from fabric.widgets.image import Image
from fabric.widgets.datetime import DateTime
from fabric.utils import logger
from fabric.widgets.wayland import WaylandWindow as Window

import subprocess, threading
from gi.repository import GLib # type: ignore

from helper import parse_for_fabric, FabricNode
from services import audio_service

# VARIABLES and CONSTANTS

BOX_SPACING = 10

#########################

def dashboard_widgets() -> list[Widget]:
    """
    a function that constructs the contents of the dashboard

    add widgets by adding to the widgets list below:

    see that it takes in FabricNode, so it can be:
    - a `Widget`
    - a `list` describing a `Box`:
        - `["name;property=value;...", widget1, widget2, ...]
    - a `tuple` describing a `CenterBox`:
        - `("name;property=value;...", [start_widgets], [center_widgets], [end_widgets])`

    properties and values work exactly like they do when constructing the equivalent class.
    or.. if they don't -> ghub issue
    the parsing function uses recursive descent, so you can stack (center)boxes in (center)boxes.
    """

    # == music widget == 
    music_title = Label(name="dashboard-music-title", h_align="start", h_expand=False,
                        label=audio_service.music_name if audio_service.music_name else "Nothing playing")
    music_artist = Label(name="dashboard-music-artist", h_align="start", h_expand=False,
                         label=audio_service.music_artist if audio_service.music_artist else "-",)

    button_prev = Button(name="dashboard-music-prev-button", label="󰒮"); button_prev.connect("clicked", audio_service.previous)
    button_play_pause = Button(name="dashboard-music-play-pause-button", label="󰐎"); button_play_pause.connect("clicked", audio_service.play_pause)
    button_next = Button(name="dashboard-music-next-button", label="󰒭"); button_next.connect("clicked", audio_service.next)

    def callback_music_widget(_: str, artist: str, name: str):
        music_title.set_property("label", name if name else "Nothing playing")
        music_artist.set_property("label", artist if artist else "-")

    audio_service.add_callback(callback_music_widget)

    
    #  == quick settings ==
    volume_slider = Scale(name="dashboard-volume", value=audio_service.get_volume()[0], min_value=0, max_value = 200)

    def vol_changed(val: Scale):
        audio_service.set_volume(val.value)

    volume_slider.connect("value-changed", callback=vol_changed)

    volume_label = Label(label = "  VOL", h_align="start")

    #circular = CircularProgressBar(name="circular", value=.5)

    widgets: list[FabricNode] = [
            ["dashboard-music;orientation='v'", music_title, music_artist, ("dashboard-music-buttons", [button_prev], [button_play_pause], [button_next])],
            ["dashboard-quick-settings;orientation='v';spacing=5;homogeneous=False;h_expand=False;v_expand=False", volume_label, volume_slider,],
            #["test", circular]
    ]
    return parse_for_fabric(widgets) 

class Dashboard(Window):
    def __init__(self, **kwargs):
        super().__init__(
            name="dashboard",
            layer="overlay",
            #anchor="right top bottom",
            anchor="right top",
            margin="0px 0px 0px 0px",
            exclusivity="none",
            keyboard_mode="on-demand",
            pass_through=False,
            #width=380,
            h_expand=False,
            v_expand=True,
            visible=False,
        )

        widgets = Box(children=dashboard_widgets(), orientation="v", spacing=BOX_SPACING)
        #widgets.set_property("homogeneous", False)
        self.dashboard_revealer = Revealer(transition_type="slide-left", transition_duration=200, child=widgets)

        self.children = Box(
            name="dashboard-box",
            orientation="v",
            spacing=BOX_SPACING,
            children=self.dashboard_revealer, 
        ) 

        self._unrevealer_connection_id = None

    def toggle(self):
        """toggle reveal of the dashboard"""

        #sorry to the code gods i only LLM'd the toggling mechanics
        revealer = self.dashboard_revealer
    
        if not revealer.child_revealed:
            super().toggle()
    
            GLib.idle_add(self._reveal_dashboard) # block until reveal
    
        elif revealer.fully_revealed:
            if self._unrevealer_connection_id != None:
                try: revealer.disconnect(self._unrevealer_connection_id)
                except: pass
    
            revealer.unreveal()
    
            self._unrevealer_connection_id = revealer.connect( # hide the window if revealed 
                "notify::child-revealed",
                self._hide_window_after_unreveal,
            )
    
    def _reveal_dashboard(self):
        """internal GLib-compatible callback for revealing the dashboard using revealer"""
        self.dashboard_revealer.reveal()
        return GLib.SOURCE_REMOVE
    
    def _hide_window_after_unreveal(self, revealer, _pspec):
        """internal function for unreveal by hiding the dashboard window itself"""
        if not revealer.child_revealed:
            revealer.disconnect(self._unrevealer_connection_id)
            self._unrevealer_connection_id = None
            self.hide() 
            




# module-level singleton for sake of session
# remove if (for some reason) unneeded
dashboard_singleton = Dashboard()
