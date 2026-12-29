from typing import Any, Iterable

import fabric
from fabric.widgets.box import Box
from fabric.widgets.image import Image
from fabric.notifications import Notification
from fabric.widgets.button import Button
from fabric.widgets.label import Label
from fabric.widgets.wayland import WaylandWindow as Window
from fabric.utils import logger

from gi.repository import GLib, GdkPixbuf # type: ignore

from helper import parse_for_fabric, FabricNode
from services import notification_service

# VARIABLES and CONSTANTS

NOTIFICATION_WIDTH = 360
NOTIFICATION_IMAGE_SIZE = 64
NOTIFICATION_SPACING = 10
NOTIFICATION_ELEMENT_SPACING = NOTIFICATION_SPACING // 2

#########################

class NotificationWidget(Box):
    def __init__(self, notification: Notification, **kwargs):
        self._notification = notification

        super().__init__(
            size = (NOTIFICATION_WIDTH, -1),
            name = "notif",
            spacing = NOTIFICATION_SPACING,
            orientatiion = "v"
        )

        container = Box(spacing = NOTIFICATION_ELEMENT_SPACING, orientation="h")

        if image_pixbuf := self._notification.image_pixbuf:
            container.add(
                Image(
                    pixbuf=image_pixbuf.scale_simple(
                        NOTIFICATION_IMAGE_SIZE, NOTIFICATION_IMAGE_SIZE,
                        GdkPixbuf.InterpType.BILINEAR,
                    )
                )
            )

        container.add(
            Box(
                spacing = NOTIFICATION_ELEMENT_SPACING,
                orientation = "v",
                children = [
                    Box(
                        Label(
                            label = self._notification.summary,
                            ellipsization="middle",
                        ).build()
                        .add_style_class("summary")
                        .unwrap()
                    ).build(
                        lambda box, _: box.pack_end(
                            Button(
                                image = Image(icon_name="close-symbolic", icon_size=14),
                                v_align = "center", h_align = "end",
                                on_clicked = lambda *_: self._notification.close(),
                            ),
                            False, False, 0
                        )
                    ),

                    Label(
                        label=self._notification.body,
                        line_wrap="word-char",
                        v_align="start",
                        h_align="start",
                    )
                    .build()
                    .add_style_class("body")
                    .unwrap(),
                ]
            )
        )
