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
    # shelltools.system('sed "s/^R= \$V.4/R= \$V.5/" -i Makefile')
    pisitools.dosed("src/Makefile", "^CFLAGS.*$", "CFLAGS=%s -fPIC -DLUA_USE_LINUX -DLUA_COMPAT_5_3 -DLUA_COMPAT_5_2 -DLUA_COMPAT_5_1" % get.CFLAGS())
    pisitools.dosed("src/Makefile", "^MYLDFLAGS.*$", "MYLDFLAGS=%s" % get.LDFLAGS())
    pisitools.dosed("lua.pc", "%VER%", "%s" % major)
    pisitools.dosed("lua.pc", "%REL%", "%s" % get.srcVERSION())
    # pisitools.dosed("lua.pc", "includedir=.*", "includedir=${prefix}/include/lua5.4")
    # pisitools.dosed("lua.pc", "-llua", "-llua5.4")

    shelltools.system ("sed -i 's/^TO_BIN= lua luac/TO_BIN= lua5.4 luac5.4/' Makefile")

    shelltools.system("sed -i 's/lua\.exe/lua5.4.exe/g' src/Makefile")
    shelltools.system("sed -i 's/luac\.exe/luac5.4.exe/g' src/Makefile")

    shelltools.system("sed -r -e '/^LUA_(SO|A|T)=/ s/lua/lua5.4/' \
        -e '/^LUAC_T=/ s/luac/luac5.4/'     \
        -i src/Makefile")

def build():
    autotools.make("linux")

def install():
    options = "TO_BIN=\"lua5.4 luac5.4\" \
               TO_LIB='liblua5.4.so liblua5.4.so.5.4 liblua5.4.so.%s'  \
               INSTALL_DATA=\"cp -d\" \
               INSTALL_TOP=\"%s/usr\"  \
               INSTALL_INC=\"%s/usr/include/lua5.4\" \
               INSTALL_MAN=%s/usr/share/man/man1" % (get.srcVERSION(), get.installDIR(),get.installDIR(),get.installDIR())
    autotools.rawInstall(options)

    pisitools.removeDir("/usr/share/lua")
    pisitools.removeDir("/usr/lib/lua")

    pisitools.dosym("/usr/lib/liblua5.4.so", "/usr/lib/liblua.so.5.4")
    pisitools.dosym("/usr/lib/liblua5.4.so", "/usr/lib/liblua.so.%s" % get.srcVERSION())

    docs = [ "*.html", "*.png", "*.css", "*.gif" ]
    for d in docs:
        pisitools.insinto("/usr/share/doc/lua5.4", "doc/%s" % d)
    pisitools.rename("/usr/share/man/man1/lua.1", "lua.%s" % get.srcVERSION())
    pisitools.rename("/usr/share/man/man1/luac.1", "luac.%s" % get.srcVERSION())

    pisitools.insinto("/usr/lib/pkgconfig", "lua.pc", "lua5.4.pc")
    pisitools.dosym("/usr/lib/pkgconfig/lua5.4.pc", "/usr/lib/pkgconfig/lua-5.4.pc")
    pisitools.dosym("/usr/lib/pkgconfig/lua5.4.pc", "/usr/lib/pkgconfig/lua54.pc")

    pisitools.dohtml("doc")
    pisitools.dodoc("README")
