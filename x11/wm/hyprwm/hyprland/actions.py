#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import cmaketools
from pisi.actionsapi import mesontools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get

def setup():
    shelltools.system("sed -i -e '/find_package.glaze/s/7...<8 //' CMakeLists.txt hyprpm/CMakeLists.txt start/CMakeLists.txt")

    cmaketools.configure("-B build \
                          -DCMAKE_BUILD_TYPE=Release \
                          -DCMAKE_INSTALL_PREFIX=/usr \
                          -DCMAKE_SKIP_RPATH=ON \
                          -DNO_SYSTEMD=ON \
                          -DCMAKE_CXX_SCAN_FOR_MODULES=OFF \
                          -G Ninja")

def build():
    mesontools.build()

def install():
    mesontools.install()

    pisitools.dodoc("LICENSE*", "README*")