#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import cmaketools
from pisi.actionsapi import mesontools
from pisi.actionsapi import pisitools

def setup():
    cmaketools.configure("-B build -G Ninja \
                          -DCMAKE_INSTALL_PREFIX=/usr \
                          -DCFGDIR=/etc/icewm \
                          -DCMAKE_BUILD_TYPE=Release \
                          -DCONFIG_LIBRSVG=ON \
                          -DCONFIG_XPM=ON \
                          -Wno-author")

def build():
    mesontools.build()

def install():
    mesontools.install()
    pisitools.removeDir("/var")

    pisitools.dodoc("AUTHORS", "COPYING", "README*", "ChangeLog")