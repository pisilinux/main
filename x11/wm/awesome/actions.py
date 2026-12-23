#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import cmaketools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get

def setup():
    shelltools.system("sed -i 's/COMMAND lua /COMMAND lua5.4 /' awesomeConfig.cmake")
    shelltools.system("sed -i 's| lua | lua5.4 |;s/lua)/lua5.4)/' tests/examples/CMakeLists.txt")
    shelltools.system("sed -i '1s|/usr/bin/env lua$|/usr/bin/env lua5.4|' build-utils/check_for_invalid_requires.lua")
    shelltools.system("""sed -i 's/"lua"/"lua5.4"/' tests/test-spawn.lua""")

    shelltools.system("sed -e '/^local Gio = lgi.Gio$/alocal GioUnix = lgi.GioUnix' \
	    -e 's/Gio\.UnixInputStream/GioUnix\.InputStream/g' \
	    -e 's/Gio\.UnixOutputStream/GioUnix\.OutputStream/g' \
	    -i lib/awful/spawn.lua tests/_client.lua tests/test-spawn.lua")


    pisitools.cflags.add("-fcommon")
    shelltools.makedirs("build")
    shelltools.cd("build")
    cmaketools.configure("-DCMAKE_INSTALL_PREFIX=/usr \
                          -DSYSCONFDIR=/etc \
                          -DCMAKE_BUILD_TYPE=MinSizeRel \
                          -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
                          -DLUA_EXECUTABLE=/usr/bin/lua5.4 \
                          -DLUA_LIBRARY=/usr/lib/liblua5.4.so \
                          -DLUA_INCLUDE_DIR=/usr/include/lua5.4", sourceDir="..")

def build():
    shelltools.cd("build")
    cmaketools.make()

def install():
    shelltools.cd("build")
    cmaketools.rawInstall("DESTDIR=%s" % get.installDIR())

    #shelltools.cd("..")
    #pisitools.dodoc("README* ")
