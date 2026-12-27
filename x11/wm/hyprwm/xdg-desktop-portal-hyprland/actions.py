#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import cmaketools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get

def setup():
    shelltools.system("rm -rf subprojects/sdbus-cpp subprojects/hyprland-protocols")

    cmaketools.configure("-G Ninja \
                          -DCMAKE_INSTALL_PREFIX=/usr \
                          -DCMAKE_INSTALL_LIBEXECDIR=/usr/lib \
                          -DCMAKE_BUILD_TYPE=Release \
                          -DSYSTEMD_SERVICES=OFF")

def build():
    shelltools.system("ninja")

def install():
    shelltools.system("DESTDIR=%s ninja install" % get.installDIR())
    pisitools.dodoc("LICENSE", "README.md")