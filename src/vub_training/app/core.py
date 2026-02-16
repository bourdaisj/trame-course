from pathlib import Path

from trame.app import TrameApp
from trame.decorators import change, controller, life_cycle

try:
    from trame_slicer.core import SlicerApp
    from .viewer_lib import MedicalViewerLogic, MedicalViewerUI
except ModuleNotFoundError:
    print("either you're on macOS or you did not install the mrml wheel")
    print("continuing")



class MedicalViewer(TrameApp):
    data: Path | None

    def __init__(self, server=None, data: Path | None = None):
        super().__init__(server)
        self._slicer_app = SlicerApp()
        self.data = data

        self._logic = MedicalViewerLogic(self._server, self._slicer_app)
        self._ui = MedicalViewerUI(self._server, self._logic.layout_manager)

        if data:
            self._logic._load_files_logic._on_load_volume_files([data.as_posix()])

        self._logic.set_ui(self._ui)

        server = self.server
        self.state.seg_mode = "brush"
        ctrl = self.ctrl

    @life_cycle.server_ready
    def load_data(self, *_args, **_kwargs) -> None:
        if self.data:
            self._logic._load_files_logic._on_load_volume_files([self.data.as_posix()])

    @property
    def ui(self):
        return self._ui.layout

    @change("seg_mode")
    def _on_segmentation_mode_updated(self, seg_mode, **kwargs):
        pass

    @controller.set("on_segmentation_saved")
    def persist_segmentation(self, segmentation_id: str) -> None:
        pass

    def reset(self):
        pass
