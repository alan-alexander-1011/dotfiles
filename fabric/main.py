from fabric import Application
from fabric.utils import get_relative_path, monitor_file, logger
from status_bar import statusbar_singleton as bar
from dashboard import dashboard_singleton as dashboard
from os.path import exists as file_exists

app = Application("bar", bar, dashboard)
CSS = get_relative_path("Style.css")

def reload_css(*args):
    #logger.info(":: reloaded css")
    while not file_exists(CSS): pass
    return app.set_stylesheet_from_file(CSS)

if __name__ == "__main__":
    monitor = monitor_file(CSS)
    monitor.connect("changed", reload_css)
    reload_css()
    app.run()

