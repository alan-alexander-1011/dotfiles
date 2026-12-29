from typing import Any, Iterable, TypeAlias

import fabric
from fabric.widgets.widget import Widget
from fabric.widgets.box import Box
from fabric.widgets.centerbox import CenterBox
from fabric.utils import logger, get_enum_member

from ast import literal_eval

import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk # type: ignore

# type aliases!

BoxNode: TypeAlias = list[str | Widget]
CenterBoxNode: TypeAlias = tuple[str | Widget, ...]

FabricNode: TypeAlias = Widget | BoxNode | CenterBoxNode

# from the key -> fields compatible with fabric's get_enum_member
# syntax of key and val: "property": [gtk_enum, {"alias": "realname"}, default_gtk_enum_const]
# TODO: add more entries
ENUM_CLASS_EQUIVALENT = {
    "transition_type": [Gtk.RevealerTransitionType, {}, Gtk.RevealerTransitionType.NONE],
    "orientation": [Gtk.Orientation, {"v": "vertical", "h": "horizontal"}, Gtk.Orientation.HORIZONTAL],
    "h_align": [Gtk.Align, {}, Gtk.Align.BASELINE],
    "v_align": [Gtk.Align, {}, Gtk.Align.BASELINE],
}


##########################################################

# DSL:
# list  -> Box(config, children...)
# tuple -> CenterBox(config, start, center, end)

def parse_for_fabric(widgets: Iterable[FabricNode]) -> list[Widget]:
    res: list[Widget] = []

    for i, thing in enumerate(widgets):
        if isinstance(thing, Widget):
            res.append(thing)

        elif isinstance(thing, (list, tuple)):
            if len(thing) == 0:
                continue

            if not isinstance(thing[0], str):
                logger.error(f"[helper.py/parse_for_fabric] dude, first item must be a string name and config: {thing!r}")
                continue

            if isinstance(thing, tuple) and len(thing) != 4:
                logger.error(f"[helper.py/parse_for_fabric] dude, centerbox tuples must have 4 positional values (conf, start, center, end). Error at: {thing!r}") 
                continue

            config: str = thing[0]
            splitted: list[str] = config.split(";")
            name: str = splitted[0].strip()

            if name == "": 
                logger.error(f"[helper.py/parse_for_fabric] dude, missing widget name: {thing!r}")
                continue
            
            #set defaults of properties here, variables are the exact same as fabric's.
            settings: dict = {
                "spacing": 10,
            }

            for str_conf in splitted[1:]:
                if str_conf == "": continue
                if "=" not in str_conf: 
                    logger.error(f"[helper.py/parse_for_fabric] srsly? malformed config? : {str_conf!r} of \"{name}\"")
                    continue

                key, value = str_conf.split("=", 1)

                try: literal = literal_eval(value.strip())
                except (ValueError, SyntaxError) as e: 
                    logger.error(f"[helper.py/parse_for_fabric] oh, malformed expression in config: {str_conf!r} of \"{name}\"")
                    continue

                try: 
                    if key in ENUM_CLASS_EQUIVALENT and isinstance(literal, str): 
                        literal = get_enum_member(ENUM_CLASS_EQUIVALENT[key][0], literal, ENUM_CLASS_EQUIVALENT[key][1], ENUM_CLASS_EQUIVALENT[key][2])
                except ValueError:
                    logger.error(
                        f"[helper.py/parse_for_fabric] "
                        f"either unknown error or.. "
                        f"no translation for property {key!r} with value {literal!r}; "
                        f"possibly unimplemented or invalid!"
                    ); continue

                settings.update({key.strip(): literal})

            if isinstance(thing, list):
                children = list(thing[1:])

                box = Box(name=name, children=parse_for_fabric(children),)

                for k, v in settings.items():
                    #logger.info(f"k: {k}; vtype: {type(v)}; vrepr: {repr(v)}")
                    box.set_property(k, v)

                res.append(box)
            else:
                start, center, end = thing[1:]

                cbox = CenterBox(name=name,
                                 start_children=parse_for_fabric(start), 
                                 center_children=parse_for_fabric(center),
                                 end_children=parse_for_fabric(end))

                for k, v in settings.items():
                    cbox.set_property(k, v)

                res.append(cbox)

        else:
            logger.error(f"[helper.py/parse_for_fabric] totally unsupported widget: {thing!r}")

    return res



##########################################################


# 

def resolve_alias(potential_alias: str, aliases: dict[str,str], default: str | None = None) -> str:
    for alias, actual in aliases.items():
        if alias == potential_alias.strip(): return actual

    if default == None: raise ValueError(f"[helper.py/resolve_alias] no alias mapping found for {potential_alias!r} with mapping {str(f'{aliases!r}')[:128]}{'...' if len(str(f'{aliases!r}')) > 128 else ''}")
    
    return default

