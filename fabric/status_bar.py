from typing import Any, Iterable

import fabric # importing the base package
from fabric.widgets.box import Box
from fabric.widgets.centerbox import CenterBox
from fabric.widgets.button import Button
from fabric.widgets.label import Label
from fabric.widgets.widget import Widget
from fabric.widgets.circularprogressbar import CircularProgressBar
#from fabric.widgets.image import Image
#from fabric.hyprland.widgets import HyprlandWorkspaces, HyprlandActiveWindow
from fabric.widgets.datetime import DateTime
from fabric.utils import logger
from fabric.widgets.wayland import WaylandWindow as Window
from fabric.notifications import Notification

from gi.repository import GLib # type: ignore

from helper import parse_for_fabric, FabricNode
from services import audio_service
from dashboard import dashboard_singleton

# VARIABLES and CONSTANTS

BOX_SPACING = 10
CENTERBOX_SPACING = 10
NOTIFICATION_WIDTH = 360
NOTIFICATION_SPACING = 10

#########################



def bar_widgets() -> tuple[list[Widget], list[Widget], list[Widget]]:
    # services

    # widgets that just used anywhere possible

    separator = Label(name="separator", label="  ")
    inv_separator = Label(name="inv-separator", label="  ")

    #-------------

    # start/left widgets

    music = Label(name="music", label=f"󰎇  {audio_service.formatted}")

    def music_changed(line, *_):
        music.set_properties(label="󰎇  "+(line or "Nothing playing"))

    audio_service.add_callback(music_changed)

    start_widgets: list[FabricNode] = [music,]
    
    #-------------

    # center widgets

    dtime = DateTime(name="dtime", formatters=["%d/%m/%Y · %H:%M"])

    center_widgets: list[FabricNode] = [dtime]
    
    #-------------

    #end widgets
    
    dashboard_btn = Button(name="dashboard-btn", 
                           child=Label(label="󰣇", name="dashboard-btn-label"), tooltip_text="Dashboard",)

    dashboard_btn.connect("clicked", lambda: dashboard_singleton.toggle())

    end_widgets: list[FabricNode] = [dashboard_btn]
    #--------------------------------------------------
    return parse_for_fabric(start_widgets), \
           parse_for_fabric(center_widgets), \
           parse_for_fabric(end_widgets)

class StatusBar(Window):
    def __init__(self, **kwargs):
        super().__init__(
            name="bar",
            layer="top",
            anchor="top left right",
            margin="10px 10px 0px 10px",
            exclusivity="auto",
            visible=False,
            **kwargs
        )

        categorized_widgets = bar_widgets()

        self.children = CenterBox(
            name="bar-box",
            start_children=Box(
                name="start-container",
                spacing=BOX_SPACING,
                children=categorized_widgets[0]
            ),

            center_children=Box(
                name="center-container",
                spacing=BOX_SPACING,
                children=categorized_widgets[1]
            ),

            end_children=Box(
                name="end-container",
                spacing=BOX_SPACING,
                children=categorized_widgets[2]
            )
        )
        
        return self.show_all()


# module-level singleton for sake of session
# remove if (for some reason) unneeded
statusbar_singleton = StatusBar()
