#!/usr/bin/python
# -*- coding: utf-8 -*-
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/copyleft/gpl.txt

from pisi.actionsapi import qt6
from pisi.actionsapi import get
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import autotools

def setup():
    # shelltools.system("/usr/lib/qt6/bin/lrelease qdirstat.pro")
    shelltools.system("qmake6-qt6 qdirstat.pro")

def build():
    # qt6.make()
    autotools.make()

def install():
    # qt6.install()
    shelltools.system("make INSTALL_ROOT=%s install" % get.installDIR())

    pisitools.dodoc("LICENSE", "README.md")
