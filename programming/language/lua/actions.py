#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import shelltools
from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import get

major = ".".join(get.srcVERSION().split(".")[:2])
nodot = major.replace(".", "")

def setup():
    pisitools.dosed("src/Makefile", "^CFLAGS.*$", "CFLAGS=%s -fPIC -DLUA_USE_LINUX" % get.CFLAGS())
    pisitools.dosed("src/Makefile", "^MYLDFLAGS.*$", "MYLDFLAGS=%s" % get.LDFLAGS())
    pisitools.dosed("lua.pc", "%VER%", "%s" % major)
    pisitools.dosed("lua.pc", "%REL%", "%s" % get.srcVERSION())

def build():
    autotools.make("linux")

def install():
    autotools.rawInstall("INSTALL_TOP=%s/usr INSTALL_MAN=%s/usr/share/man/man1 INSTALL_LIB=%s/usr/lib/ TO_LIB='liblua.so.%s'" % (get.installDIR(), get.installDIR(), get.installDIR(), get.srcVERSION()))
    shelltools.chmod("%s/usr/lib/liblua.so.%s" % (get.installDIR(), get.srcVERSION()), 0o755)

    pisitools.dosym("/usr/lib/liblua.so.%s" % get.srcVERSION(), "/usr/lib/liblua.so.%s" % major)
    pisitools.dosym("/usr/lib/liblua.so.%s" % get.srcVERSION(), "/usr/lib/liblua.so")
    pisitools.dosym("/usr/lib/liblua.so.%s" % get.srcVERSION(), "/usr/lib/liblua%s.so" % major)

    pisitools.dosym("/usr/bin/lua", "/usr/bin/lua%s" % major)
    pisitools.dosym("/usr/bin/luac", "/usr/bin/luac%s" % major)

    pisitools.insinto("/usr/lib/pkgconfig", "lua.pc")
    pisitools.dosym("/usr/lib/pkgconfig/lua.pc", "/usr/lib/pkgconfig/lua-%s.pc" % major)
    pisitools.dosym("/usr/lib/pkgconfig/lua.pc", "/usr/lib/pkgconfig/lua%s.pc" % major)
    pisitools.dosym("/usr/lib/pkgconfig/lua.pc", "/usr/lib/pkgconfig/lua%s.pc" % nodot)

    #free directory
    pisitools.removeDir("usr/lib/lua/")
    pisitools.removeDir("usr/share/lua/")

    pisitools.dohtml("doc")
    pisitools.dodoc("README")
