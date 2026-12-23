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

def setup():
    pisitools.dosed("src/Makefile", "^CFLAGS.*$", "CFLAGS=%s -fPIC -DLUA_USE_LINUX -DLUA_COMPAT_5_3 -DLUA_COMPAT_5_2 -DLUA_COMPAT_5_1" % get.CFLAGS())
    pisitools.dosed("src/Makefile", "^MYLDFLAGS.*$", "MYLDFLAGS=%s" % get.LDFLAGS())
    pisitools.dosed("lua.pc", "%VER%", "%s" % major)
    pisitools.dosed("lua.pc", "%REL%", "%s" % get.srcVERSION())
    pisitools.dosed("lua.pc", "includedir=.*", "includedir=${prefix}/include/lua5.4")
    pisitools.dosed("lua.pc", "-llua", "-llua5.4")

def build():
    autotools.make("linux")

def install():
    autotools.rawInstall("INSTALL_TOP=%s/usr INSTALL_INC=%s/usr/include/lua5.4 INSTALL_MAN=%s/usr/share/man/man1 INSTALL_LIB=%s/usr/lib TO_LIB='liblua.so.%s'" % (get.installDIR(), get.installDIR(), get.installDIR(), get.installDIR(), get.srcVERSION()))

    pisitools.domove("/usr/bin/lua", "/usr/bin", "lua5.4")
    pisitools.domove("/usr/bin/luac", "/usr/bin", "luac5.4")

    pisitools.insinto("/usr/lib", "src/liblua.so.%s" % major)
    pisitools.dosym("/usr/lib/liblua.so.%s" % get.srcVERSION(), "/usr/lib/liblua5.4.so")

    pisitools.insinto("/usr/lib/pkgconfig", "lua.pc", "lua5.4.pc")
    pisitools.dosym("/usr/lib/pkgconfig/lua5.4.pc", "/usr/lib/pkgconfig/lua-5.4.pc")
    pisitools.dosym("/usr/lib/pkgconfig/lua5.4.pc", "/usr/lib/pkgconfig/lua54.pc")

    pisitools.rename("/usr/share/man/man1/lua.1", "lua5.4.1")
    pisitools.rename("/usr/share/man/man1/luac.1", "luac5.4.1")

    pisitools.removeDir("/usr/lib/lua")
    pisitools.removeDir("/usr/share/lua")

    pisitools.dohtml("doc")
    pisitools.dodoc("README")
