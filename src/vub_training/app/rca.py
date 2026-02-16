from trame.app import get_server
from trame.ui.vuetify3 import SinglePageLayout
from trame.widgets import rca,vuetify3 as vuetify, html
from .vtk_lib import setup_vtk

server = get_server()
state, ctrl = server.state, server.controller

render_window, renderer, cone_source = setup_vtk()
view_handler = None
DEFAULT_RESOLUTION = 6

def reset_resolution():
    state.resolution = DEFAULT_RESOLUTION

@ctrl.set("view_reset_camera")
def reset_camera():
    if not view_handler:
        return
    renderer.ResetCamera()
    view_handler.update()

@state.change("resolution")
def update_cone(resolution, **kwargs):
    if not view_handler:
        return
    cone_source.SetResolution(resolution)
    view_handler.update()


with SinglePageLayout(server, full_height=True) as layout:
    layout.title.set_text("RCA rendering")

    with layout.footer.clear() as footer:
        footer.classes = "text-caption"
        with layout.toolbar:
            vuetify.VSpacer()
            vuetify.VSlider(
                v_model=("resolution", DEFAULT_RESOLUTION),
                min=3,
                max=60,
                step=1,
                hide_details=True,
                density="compact",
                style="max-width: 300px",
            )
            html.Span("{{ resolution }}")

            vuetify.VBtn(icon="mdi-crop-free", click=ctrl.view_reset_camera)
            vuetify.VBtn(icon="mdi-undo-variant", click=reset_resolution)

        with layout.content:
            with vuetify.VContainer(
                fluid=True,
                classes="pa-0 fill-height position-relative",
            ):
                view = rca.RemoteControlledArea(
                    display="image",
                )
                view_handler = view.create_view_handler(
                    render_window,
                )
def main():

    server.start()


