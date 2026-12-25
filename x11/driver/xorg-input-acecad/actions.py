# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/copyleft/gpl.txt.

from pisi.actionsapi import get
from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools


def setup():
    # shelltools.system("sed -i 's/\bRemoveEnabledDevice\b/xf86RemoveEnabledDevice/g' src/acecad.c")
    shelltools.system("sed -i 's/\\bRemoveEnabledDevice\\b/xf86RemoveEnabledDevice/g' src/acecad.c")
    shelltools.system("sed -i 's/xf86RemoveEnabledDevice *(local->fd)/xf86RemoveEnabledDevice(local)/g' src/acecad.c")
    #autotools.autoreconf("-fiv")
    autotools.configure("\
                         --disable-static \
                         --disable-silent-rules \
                        ")

def build():
    autotools.make()

def install():
    autotools.rawInstall("DESTDIR=%s" % get.installDIR())
    pisitools.dodoc("COPYING", "ChangeLog", "README")
