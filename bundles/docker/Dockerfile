FROM --platform=x86_64 kitware/trame:uv-glvnd

# trame-slicer MRML wheels needs python 3.10
ENV PYTHON_VERSION=3.10
ENV TRAME_PYTHON=3.10

# Always vue3 for client version
ENV TRAME_CLIENT_TYPE=vue3

# currently, installing libxrender1 is necessary for trame-slicer
RUN apt-get update && apt-get install -y libturbojpeg libxrender1

# Copy the local app and the deploy directory
COPY --chown=trame-user:trame-user . /local-app
COPY --chown=trame-user:trame-user ./bundles/docker /deploy

RUN /opt/trame/entrypoint.sh build
RUN gosu trame-user uv pip install --no-cache-dir https://github.com/KitwareMedical/trame-slicer/releases/download/v1.4.0/vtk_mrml-9.4.0-cp310-cp310-manylinux_2_35_x86_64.whl
