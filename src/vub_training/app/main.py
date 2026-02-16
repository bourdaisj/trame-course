from .core import MedicalViewer
from pathlib import Path
from trame.app import get_server

def main(server=None, **kwargs):
    server = get_server()
    server.cli.add_argument("--data", help="path to data to load", dest="data", type=Path)
    args, _ = server.cli.parse_known_args()
    app = MedicalViewer(server, args.data)

    app.server.start(**kwargs)

if __name__ == "__main__":
    main()
